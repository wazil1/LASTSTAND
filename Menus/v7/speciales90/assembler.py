from pathlib import Path
import sys,subprocess,tempfile,os
here=Path(__file__).resolve().parent
root=here.parents[2]
sys.path.insert(0,str(here.parent/'architecture90'))
from place import ajouter,build
base=root/'Menus/LAST-STAND-SURVIE-90-PARTICULES-V2.rbxl'
dest=base.with_name('LAST-STAND-SURVIE-90-SPECIALES.rbxl')
a=root/'armes-speciales'
tools=Path(os.environ.get('LUAU_BIN',Path.home()/'Documents/RobloxProjects/Hardware_Empire_Codex/.tools/luau'))
def read(p): return p.read_text('utf-8-sig')
def patch(s,*pairs):
    for old,new in pairs:
        assert s.count(old)==1,(old,s.count(old))
        s=s.replace(old,new)
    return s
def section(s,start,end,new):
    i=s.index(start)
    return s[:i]+new+s[s.index(end,i):]

def fusion(src):
    combat='StarterPlayer/StarterPlayerScripts/Combat'
    hud=combat+'/Hud'
    survie='ServerScriptService/Survie'
    out={}
    special='player:GetAttribute("ArmeSpecialeLS")'
    out[combat]=patch(src[combat],
        ('local function shot(mode)','local function shot(mode)\n        if '+special+' then fire05.clear() return end'),
        ('if id=="LSFire" then','if id=="LSFire" then\n                if '+special+' then fire05.clear() return Enum.ContextActionResult.Sink end'),
        ('if id == "LSReload" and','if id == "LSReload" and not '+special+' and'),
        ('fireNow=fire05.step(now)','if '+special+' then fire05.clear() else fireNow=fire05.step(now) end'),
        ('local scope = obj.meta.scoped','local scope = not '+special+' and obj.meta.scoped'),
        ('ui.scope.Visible, ui.view.Visible = scope,not scope','ui.scope.Visible, ui.view.Visible = scope,not scope and not '+special))
    out[hud]=patch(src[hud],('local function ammo(name:', 'local normal90,liens90={},{}\n local function ammo(name:'),
        ('model.Text = if player:GetAttribute("Recharge") then','''normal90={name,size,count,stock,slot}
        local spe=player:GetAttribute("ArmeSpecialeLS")
        local recharge=player:GetAttribute("Recharge")
        if spe then
            name=player:GetAttribute("SpecialeNomLS") or spe
            size=player:GetAttribute("SpecialeTaille") or 1
            count=player:GetAttribute("SpecialeChargeur") or 0
            stock,slot=1,5
            recharge=player:GetAttribute("SpecialeRecharge")
        end
        model.Text = if recharge then'''),
        ('reserve.Text = if size == 0 then "" else "/ "..stock','reserve.Text = if size == 0 then "" elseif spe then "/ ∞" else "/ "..stock'),
        ('-- Projection dans la zone sûre.', '''for _,key in {"ArmeSpecialeLS","SpecialeNomLS","SpecialeTaille","SpecialeChargeur","SpecialeRecharge"} do
        table.insert(liens90,player:GetAttributeChangedSignal(key):Connect(function()
            if normal90[1] then ammo(table.unpack(normal90)) end
        end))
    end
    -- Projection dans la zone sûre.'''),
        ('destroy=function()', 'destroy=function() for _,link in liens90 do link:Disconnect() end'))
    out[survie]=patch(src[survie],('local function live(m)','''require(script.Speciales)({current=function() return current end,creditKill=creditKill,alive=alive,combat=combat})
local function live(m)'''),('if weapon~=(st.weapon or st.kit.id)', '''if p:GetAttribute("ArmeSpecialeLS") and (action=="shoot" or action=="reload") then return end
    if weapon~=(st.weapon or st.kit.id)'''))
    # Les profils statiques de la carte ne sont plus édités après leur fabrication.
    menus=combat.rsplit('/',1)[0]+'/Menus'
    out[menus]=patch(src[menus],("""local copy=assets:CreateEditableMeshAsync(Content.fromObject(mesh),{FixedSize=true})
  mesh:Destroy()
  assert(copy,"profil indisponible")
  local s=assets:CreateMeshPartAsync(Content.fromObject(copy))""","""local ok,status,content=pcall(function()
    return assets:CreateDataModelContentAsync(Content.fromObject(mesh))
  end)
  if not ok or status~=Enum.CreateContentResult.Success then
    local copy=assets:CreateEditableMeshAsync(Content.fromObject(mesh),{FixedSize=true})
    assert(copy,"profil indisponible")
    track90(copy)
    content=Content.fromObject(copy)
  end
  mesh:Destroy()
  local s=assets:CreateMeshPartAsync(content)"""),('track90(copy)\n  cache[id]=s','cache[id]=s'))
    scripts={}
    def add(path,s,kind='ModuleScript'):
        assert path not in scripts and path not in src
        scripts[path]=(kind,s)
    integ=a/'integration/scripts'
    server=patch(read(integ/'Speciales.luau'),('local MODE_ESSAI = true','local MODE_ESSAI = false'),
        ('if not st or not st.ready then','if not st or not st.ready or st.frozen or st.offer then'),
        ('math.abs(dir.Magnitude - 1) > 0.001','not (math.abs(dir.Magnitude - 1) <= 0.001)'),
        ('(tete.Position - origine).Magnitude > 5','not ((tete.Position - origine).Magnitude <= 5)'))
    add(survie+'/Speciales',server)
    client=combat.rsplit('/',1)[0]+'/ArmesSpeciales'
    s=read(integ/'ArmesSpeciales.client.luau')
    s=section(s,'local dossier =','local Moteur =','''local Anim = script
local dossier = script:WaitForChild("Fabrique")
local Branchement = require(script:WaitForChild("Branchement"))
''')
    s=section(s,'task.spawn(function() -- les images','local rang','')
    s=patch(s,('local ESSAIS = true','local ESSAIS = false'),
        ('return UIS.MouseBehavior ==','return not UIS:GetFocusedTextBox() and UIS.MouseBehavior =='),
        ('function prendre(n, sansGeste)\n\tranger(false)','''local chargement=false
function prendre(n, sansGeste)
    if chargement then return end
    ranger(true)'''),
        ('local mains = mesGants()\n\tlocal m, erreur = Moteur.creer(nom, { essai = essaiDe(nom), gants = mains })','''chargement=true
    local mission=joueur:GetAttribute("EnMission")
    local mains = mesGants()
    local ok,m,erreur=pcall(Moteur.creer,nom,{essai=essaiDe(nom),gants=mains})
    chargement=false
    if not ok then warn(nom,m) return end
    if not possible() or joueur:GetAttribute("EnMission")~=mission then
        if m then m.detruire() end
        remote:FireServer("ranger")
        return
    end'''),('ranger(suite == nil)','ranger(true)'))
    s=section(s,'local function mesGants()', 'local sansMains', """local tenues={}
local function mesGants()
    local id=joueur:GetAttribute("PersonnageLS")
    if not tenues[id] then id=59 end
    gants=tenues[id]
    return gants
end
task.spawn(function()
    local fabriquer=require(dossier)
    for id=59,62 do
        local ok,g=pcall(Gants.creer,id)
        if ok then tenues[id]=g else warn(g) break end
    end
    for _,nom in liste do
        local ok,err=pcall(fabriquer,nom,true)
        if not ok then warn(nom,err) end
    end
end)
""")
    add(client,s,'LocalScript')
    animations=a/'animations'
    moteur=section(read(animations/'commun/Moteur.luau'),'local dossier = Replicated:','local echelle = Moteur.ECHELLE','local arme=require(script.Parent.Fabrique)(code)\n    ')
    add(client+'/Moteur',moteur)
    add(client+'/Gants',read(animations/'commun/Gants.luau'))
    add(client+'/Fabrique',read(here/'Fabrique.luau'))
    for path in sorted(animations.glob('*/Animations.luau')):
        add(client+'/'+path.parent.name,read(path))
    add(client+'/Branchement',read(a/'roblox/studio/effets/Branchement.luau').replace('script.Parent:FindFirstChild(code)','script:FindFirstChild(code)'))
    for path in sorted((a/'roblox/effets').glob('*.luau')):
        add(client+'/Branchement/'+path.stem,read(path))
    for path in sorted((a/'roblox/import').glob('*/manifeste.json')):
        name=path.parent.name
        add(client+'/Fabrique/'+name,'return [==['+read(root/'tmp/fusion90'/(name+'.json'))+']==]')
    return out,scripts

if __name__=='__main__':
    assert __debug__
    data=base.read_bytes()
    _,src,maps,count=build.extract(base)
    out,scripts=fusion(src)
    expected=out|{k:v for k,(_,v) in scripts.items()}
    with tempfile.TemporaryDirectory(dir=here) as folder:
        for i,(k,v) in enumerate(expected.items()):
            path=Path(folder)/(str(i)+k.split('/')[-1]+'.luau')
            path.write_text(v,'utf8')
            subprocess.run([tools/'luau-compile.exe','--null',path],check=True,stdout=subprocess.DEVNULL)
        result=ajouter(build.repack(data,{src[k]:v for k,v in out.items()}),scripts)
        stage=Path(folder)/dest.name
        stage.write_bytes(result)
        _,check,maps2,total=build.extract(stage)
        assert check==src|expected and maps==maps2 and total==count+len(scripts) and data==base.read_bytes()
        if dest.exists() and dest.read_bytes()!=result: raise FileExistsError(dest)
        if not dest.exists(): stage.rename(dest)
        print(dest,len(expected),'compilés',total,'relus',build.sha(result))
