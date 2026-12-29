-- Géométrie locale issue des FBX. Seule l'arme en main occupe le budget EditableMesh.
local assets = game:GetService("AssetService")
local http = game:GetService("HttpService")
local function vec(t) return Vector3.new(t[1],t[2],t[3]) end

local function forme(p, ressources)
    local mesh = assets:CreateEditableMesh()
    assert(mesh, "budget EditableMesh")
    table.insert(ressources,mesh)
    local ids, couleurs = {}, {}
    local v,f = p.v,p.f
    for i=1,#v,3 do
        table.insert(ids,mesh:AddVertex(Vector3.new(v[i],v[i+1],v[i+2])/10000))
    end
    for i=1,#f,if p.couleur then 4 else 3 do
        local face=mesh:AddTriangle(ids[f[i]],ids[f[i+1]],ids[f[i+2]])
        if p.couleur then
            local k=f[i+3]
            local color=couleurs[k]
            if not color then
                color=mesh:AddColor(Color3.new(math.floor(k/4096)/63,math.floor(k/64)%64/63,k%64/63),1)
                couleurs[k]=color
            end
            mesh:SetFaceColors(face,{color,color,color})
        end
    end
    local status,content=assets:CreateDataModelContentAsync(Content.fromObject(mesh))
    if status==Enum.CreateContentResult.Success then
        mesh:Destroy()
        table.remove(ressources)
    else
        local fixed=assets:CreateEditableMeshAsync(Content.fromObject(mesh),{FixedSize=true})
        if fixed then
            mesh:Destroy()
            mesh=fixed
            ressources[#ressources]=mesh
        end
        content=Content.fromObject(mesh)
    end
    local part=assets:CreateMeshPartAsync(content,{CollisionFidelity=Enum.CollisionFidelity.Box})
    part.DoubleSided=p.doubleFace
    part.Color=Color3.new(1,1,1)
    return part
end

local function construire(code)
    local info=http:JSONDecode(require(script:WaitForChild(code)))
    local model=Instance.new("Model")
    model.Name=code
    local root=Instance.new("Part")
    root.Name="Racine"
    root.Anchored=true
    root.Transparency=1
    root.Size=Vector3.one*.2
    root.CFrame=CFrame.identity
    root.Parent=model
    model.PrimaryPart=root
    local ressources={}
    model.Destroying:Once(function()
        for _,mesh in ressources do mesh:Destroy() end
    end)
    for name,pos in info.attaches do
        local point=Instance.new("Attachment")
        point.Name=name
        point.Position=vec(pos)
        point.Parent=root
    end
    local simples=0
    for name,p in info.pieces do
        local ok,part=pcall(forme,p,ressources)
        if not ok then
            if simples==0 then warn(code,name,part) end
            simples+=1
            part=Instance.new("Part")
            part.Size=vec(p.taille)
            if p.couleur then part.Color=Color3.fromRGB(table.unpack(p.couleur)) end
        end
        part.Name=name
        part.CFrame=CFrame.new(vec(p.centre))
        part.Massless=true
        part.Material=Enum.Material.SmoothPlastic
        local style=p.uni or p.verre
        if style then
            part.Color=Color3.fromRGB(table.unpack(style.couleur))
            part.Transparency=style.transparence
            if p.uni then
                part.Material=Enum.Material.Neon
                part:SetAttribute("LS_Force",style.force)
            end
        elseif p.type=="alpha" then part.Transparency=.02 end
        part.Parent=model
        local pivot=CFrame.new(vec(p.pivot))
        part.PivotOffset=part.CFrame:ToObjectSpace(pivot)
        local joint=Instance.new(if p.mobile then "Motor6D" else "WeldConstraint")
        joint.Name=name
        if p.mobile then joint.C0=pivot joint.C1=part.PivotOffset end
        joint.Part0=root
        joint.Part1=part
        joint.Parent=root
    end
    model:SetAttribute("PiecesSimplifiees",simples)
    return model
end


-- Les modèles originaux restent hors du monde. Les clones partagent le contenu figé.
local cache, enCours={},{}
return function(code,preparer)
    while enCours[code] do task.wait() end
    if not cache[code] then
        enCours[code]=true
        local ok,model=pcall(construire,code)
        enCours[code]=nil
        if not ok then error(model) end
        cache[code]=model
    end
    if not preparer then return cache[code]:Clone() end
end
