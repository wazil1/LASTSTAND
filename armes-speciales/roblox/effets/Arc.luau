--!strict
-- Éclair brisé qui se redessine, partagé par 52A-patin et 52C-catenaire. Client seulement.
-- Un trait = des Beams droits bout à bout : cœur presque blanc et gaine bleue, comme dans arme.py.
-- Toutes les mesures d'un trait sont en unités Blender ; `echelle` les convertit en studs.
-- Repère d'une arme : droite = +X, haut = +Y, bouche = -Z, origine au centre de l'arme.

local RunService = game:GetService("RunService")

local hasard = Random.new()
local RECOUVREMENT = 0.35 -- chaque tronçon dépasse un peu : pas de trou dans les angles
local PEAU = 1.6 -- avec la texture, la gaine est plus large car son bord est fondu

export type Reglages = {
	segments: number, -- méthode "milieu" : 2, 4, 8 ou 16
	methode: "hasard" | "milieu", -- "hasard" = Patin, "milieu" = Caténaire
	amplitude: Vector3,
	rayon: number,
	bouts: { number }, -- grosseur au début, au milieu, à la fin
	gaine: number, -- grosseur de la gaine par rapport au cœur, 0 = sans gaine
	branches: number,
	brancheSegments: number,
	brancheRayon: number,
	brancheMin: Vector3, -- écart le plus petit et le plus grand d'un pas de branche
	brancheMax: Vector3,
	brancheEntiere: boolean, -- false : branches plus courtes sur un trait court
	avance: number, -- rapproche le trait de la caméra (verre, vapeur)
}

export type Apparence = {
	coeur: Color3,
	filet: Color3, -- traits sans gaine
	gaine: Color3,
	textureGaine: string, -- "" = bande unie transparente
}

export type OptionsCommunes = {
	echelle: number?, -- studs par unité Blender ; absent = mesurée sur le modèle
	repere: CFrame?, -- centre de l'arme dans le monde ; absent = calculé sur le modèle
	cotes: ("deux" | "gauche" | "droite")?, -- "gauche" suffit en première personne
	qualite: ("haute" | "basse")?, -- "basse" : armes des autres joueurs, téléphones
	manuel: boolean?, -- true : pas de connexion, appeler soi-même effet:avancer(dt)
	parentTir: Instance?, -- où ranger l'éclair du tir ; absent = workspace
	portee: number?, -- longueur du tir en studs quand aucune cible n'est donnée
	largeurTir: number?, -- multiplie la grosseur du tir
}

export type Reference = { piece: string, centre: Vector3, taille: Vector3 }

type Troncon = { a: Attachment, b: Attachment, coeur: Beam, gaine: Beam?, debut: number, fin: number }

-- ───────────── un trait ─────────────

local Trait = {}
Trait.__index = Trait

type DonneesTrait = {
	depart: Attachment,
	arrivee: Attachment,
	support: BasePart,
	reglages: Reglages,
	echelle: number,
	amplitude: Vector3,
	intensite: number,
	eteint: boolean,
	troncons: { Troncon },
	branches: { { Troncon } },
}
export type Trait = typeof(setmetatable({} :: DonneesTrait, Trait))

local function nouveauFaisceau(a: Attachment, b: Attachment, nom: string, couleur: Color3): Beam
	local f = Instance.new("Beam")
	f.Name = nom
	f.Attachment0 = a
	f.Attachment1 = b
	f.FaceCamera = true
	f.Segments = 1
	f.CurveSize0 = 0
	f.CurveSize1 = 0
	f.Color = ColorSequence.new(couleur)
	f.LightInfluence = 0
	f.TextureSpeed = 0
	f.Enabled = false
	return f
end

local function nouveauTroncon(support: BasePart, r: Reglages, app: Apparence, echelle: number, avecGaine: boolean, debut: number, fin: number): Troncon
	local a = Instance.new("Attachment")
	a.Name = "Arc"
	local b = Instance.new("Attachment")
	b.Name = "Arc"
	local coeur = nouveauFaisceau(a, b, "Coeur", if avecGaine then app.coeur else app.filet)
	coeur.LightEmission = 0 -- reste blanc même devant un décor clair
	coeur.Brightness = 4
	coeur.Transparency = NumberSequence.new(0)
	coeur.ZOffset = (r.avance + 0.004) * echelle
	coeur.Parent = a
	local gaine: Beam? = nil
	if avecGaine then
		local g = nouveauFaisceau(a, b, "Gaine", app.gaine)
		g.LightEmission = 1
		g.Brightness = 2
		g.ZOffset = r.avance * echelle
		if app.textureGaine ~= "" then
			g.Texture = app.textureGaine
			g.TextureMode = Enum.TextureMode.Stretch
			g.TextureLength = 1
			g.Transparency = NumberSequence.new(0.1)
		else
			g.Transparency = NumberSequence.new(0.6)
		end
		g.Parent = a
		gaine = g
	end
	a.Parent = support
	b.Parent = support
	return { a = a, b = b, coeur = coeur, gaine = gaine, debut = debut, fin = fin }
end

local function grosseur(bouts: { number }, t: number): number
	if t < 0.5 then
		return bouts[1] + (bouts[2] - bouts[1]) * t * 2
	end
	return bouts[2] + (bouts[3] - bouts[2]) * (t - 0.5) * 2
end

local function ecart(amplitude: Vector3): Vector3
	return Vector3.new(
		hasard:NextNumber(-1, 1) * amplitude.X,
		hasard:NextNumber(-1, 1) * amplitude.Y,
		hasard:NextNumber(-1, 1) * amplitude.Z
	)
end

-- Écarts à la ligne droite, du début à la fin (nuls aux deux bouts).
local function tracer(n: number, amplitude: Vector3, methode: string): { Vector3 }
	if methode == "milieu" then
		local points = { Vector3.zero, Vector3.zero }
		local a = amplitude
		while #points - 1 < n do
			local suite = { points[1] }
			for i = 2, #points do
				table.insert(suite, (points[i - 1] + points[i]) / 2 + ecart(a))
				table.insert(suite, points[i])
			end
			points = suite
			a *= 0.52
		end
		return points
	end
	local points = { Vector3.zero }
	for k = 1, n - 1 do
		table.insert(points, ecart(amplitude) * math.sqrt(math.sin(math.pi * k / n)))
	end
	table.insert(points, Vector3.zero)
	return points
end

local function poser(liste: { Troncon }, points: { Vector3 }, depasse: number)
	for i, tr in liste do
		local p, q = points[i], points[i + 1]
		local d = q - p
		local u = if d.Magnitude > 1e-6 then d.Unit * depasse else Vector3.zero
		tr.a.Position = if i > 1 then p - u else p
		tr.b.Position = if i < #liste then q + u else q
	end
end

function Trait.dessiner(self: Trait)
	local r, e = self.reglages, self.echelle
	local base = self.depart.CFrame
	local a = base.Position
	local b = self.support.CFrame:PointToObjectSpace(self.arrivee.WorldPosition)
	local n = #self.troncons
	local ecarts = tracer(n, self.amplitude, r.methode)
	local points: { Vector3 } = {}
	for i = 0, n do
		table.insert(points, a:Lerp(b, i / n) + base:VectorToWorldSpace(ecarts[i + 1]))
	end
	poser(self.troncons, points, r.rayon * e * RECOUVREMENT)
	local ampleur = if r.brancheEntiere then 1 else math.min(1, (b - a).Magnitude / e)
	for _, branche in self.branches do
		local p = points[hasard:NextInteger(2, math.max(2, n))]
		local suite = { p }
		for _ = 1, #branche do
			local pas = Vector3.new(
				hasard:NextNumber(r.brancheMin.X, r.brancheMax.X),
				hasard:NextNumber(r.brancheMin.Y, r.brancheMax.Y),
				hasard:NextNumber(r.brancheMin.Z, r.brancheMax.Z)
			)
			p += base:VectorToWorldSpace(pas * e * ampleur)
			table.insert(suite, p)
		end
		poser(branche, suite, 0)
	end
end

local function largeurs(liste: { Troncon }, force: number, gaine: number)
	local visible = force > 0.01
	for _, tr in liste do
		tr.coeur.Width0 = tr.debut * force
		tr.coeur.Width1 = tr.fin * force
		tr.coeur.Enabled = visible
		local g = tr.gaine
		if g then
			g.Width0 = tr.debut * force * gaine
			g.Width1 = tr.fin * force * gaine
			g.Enabled = visible
		end
	end
end

-- Grosseur du trait : 0 = éteint, 1 = comme sur l'image validée.
function Trait.regler(self: Trait, intensite: number, eteint: boolean?)
	local trou = eteint == true
	if self.intensite == intensite and self.eteint == trou then
		return
	end
	self.intensite = intensite
	self.eteint = trou
	local force = if trou then 0 else intensite
	local r = self.reglages
	local premiere = self.troncons[1]
	local peau = if premiere.gaine and premiere.gaine.Texture ~= "" then r.gaine * PEAU else r.gaine
	largeurs(self.troncons, force, peau)
	for _, branche in self.branches do
		largeurs(branche, force, 0)
	end
end

function Trait.detruire(self: Trait)
	for _, tr in self.troncons do
		tr.a:Destroy()
		tr.b:Destroy()
	end
	for _, branche in self.branches do
		for _, tr in branche do
			tr.a:Destroy()
			tr.b:Destroy()
		end
	end
	table.clear(self.troncons)
	table.clear(self.branches)
end

local function nouveauTrait(depart: Attachment, arrivee: Attachment, r: Reglages, app: Apparence, echelle: number): Trait
	local support = depart.Parent :: BasePart
	local troncons: { Troncon } = {}
	local d = r.rayon * 2 * echelle
	for i = 1, r.segments do
		local g0 = grosseur(r.bouts, (i - 1) / r.segments) * d
		local g1 = grosseur(r.bouts, i / r.segments) * d
		table.insert(troncons, nouveauTroncon(support, r, app, echelle, r.gaine > 0, g0, g1))
	end
	local branches: { { Troncon } } = {}
	for _ = 1, r.branches do
		local branche: { Troncon } = {}
		local db, n = r.brancheRayon * 2 * echelle, r.brancheSegments
		for i = 1, n do
			table.insert(branche, nouveauTroncon(support, r, app, echelle, false, db * (1 - 0.85 * (i - 1) / n), db * (1 - 0.85 * i / n)))
		end
		table.insert(branches, branche)
	end
	local trait = setmetatable({
		depart = depart,
		arrivee = arrivee,
		support = support,
		reglages = r,
		echelle = echelle,
		amplitude = r.amplitude * echelle,
		intensite = 0,
		eteint = false,
		troncons = troncons,
		branches = branches,
	} :: DonneesTrait, Trait)
	return trait
end

-- ───────────── la régie d'une arme : une seule connexion pour tout ─────────────

local Regie = {}
Regie.__index = Regie

export type Groupe = {
	traits: { Trait },
	min: number, -- temps entre deux dessins, en secondes
	max: number,
	trous: number, -- chance qu'un trait saute un dessin
	intensite: number,
	avant: (() -> ())?,
	prochaine: number,
}

export type Lampe = {
	lumiere: PointLight,
	base: number,
	force: number,
	pointe: number,
	debut: number,
	duree: number,
	prochaine: number,
	alea: number,
}

export type Tir = { a: Attachment, b: Attachment, trait: Trait, source: Attachment?, debut: number, duree: number, actif: boolean, prochaine: number }

type DonneesRegie = {
	modele: Instance,
	repere: CFrame,
	echelle: number,
	secours: BasePart,
	apparence: Apparence,
	parentTir: Instance,
	temps: number,
	fini: boolean,
	groupes: { Groupe },
	lampes: { Lampe },
	tirs: { Tir },
	instances: { Instance },
	connexions: { RBXScriptConnection },
	attente: { { quand: number, faire: () -> () } },
}
export type Regie = typeof(setmetatable({} :: DonneesRegie, Regie))

-- Montage.luau donne à chaque liaison le nom de sa pièce : on ne garde que les vraies pièces.
local function trouverPiece(modele: Instance, nom: string): BasePart?
	for _, x in modele:GetDescendants() do
		if x.Name == nom and x:IsA("BasePart") then
			return x
		end
	end
	return nil
end

-- Pose un point sur une pièce. `position` : repère de l'arme, en unités Blender. L'arme doit être au repos.
function Regie.attache(self: Regie, piece: string, position: Vector3, nom: string): Attachment
	local trouvee = trouverPiece(self.modele, piece)
	local support = self.secours
	if trouvee then
		support = trouvee
	else
		warn(`[effets-elec] pièce absente : {piece}, effet posé sur {support.Name}`)
	end
	local a = Instance.new("Attachment")
	a.Name = nom
	a.CFrame = support.CFrame:ToObjectSpace(self.repere * CFrame.new(position * self.echelle))
	a.Parent = support
	table.insert(self.instances, a)
	return a
end

function Regie.trait(self: Regie, depart: Attachment, arrivee: Attachment, reglages: Reglages): Trait
	return nouveauTrait(depart, arrivee, reglages, self.apparence, self.echelle)
end

function Regie.groupe(self: Regie, traits: { Trait }, min: number, max: number, trous: number, avant: (() -> ())?): Groupe
	local g: Groupe = { traits = traits, min = min, max = max, trous = trous, intensite = 1, avant = avant, prochaine = 0 }
	table.insert(self.groupes, g)
	return g
end

function Regie.lampe(self: Regie, attache: Attachment, brillance: number, portee: number, couleur: Color3): Lampe
	local l = Instance.new("PointLight")
	l.Name = "Lueur"
	l.Color = couleur
	l.Range = portee * self.echelle
	l.Shadows = false
	l.Brightness = 0
	l.Parent = attache
	local lampe: Lampe = { lumiere = l, base = brillance, force = 1, pointe = 0, debut = 0, duree = 1, prochaine = 0, alea = 1 }
	table.insert(self.lampes, lampe)
	return lampe
end

-- Coup de lumière qui retombe seul.
function Regie.pointe(self: Regie, lampe: Lampe, pointe: number, duree: number)
	lampe.pointe = pointe
	lampe.debut = self.temps
	lampe.duree = duree
end

function Regie.plusTard(self: Regie, delai: number, faire: () -> ())
	table.insert(self.attente, { quand = self.temps + delai, faire = faire })
end

-- Éclair libre dans le monde (le tir). Mesures en studs. Réutilisé à chaque tir.
function Regie.nouveauTir(self: Regie, reglages: Reglages, duree: number): Tir
	local p = Instance.new("Part")
	p.Name = "LASTSTAND_Tir"
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = false
	p.Transparency = 1
	p.Size = Vector3.new(0.1, 0.1, 0.1)
	local a = Instance.new("Attachment")
	a.Parent = p
	local b = Instance.new("Attachment")
	b.Parent = p
	p.Parent = self.parentTir
	table.insert(self.instances, p)
	local tir: Tir = { a = a, b = b, trait = nouveauTrait(a, b, reglages, self.apparence, 1), source = nil, debut = 0, duree = duree, actif = false, prochaine = 0 }
	table.insert(self.tirs, tir)
	return tir
end

function Regie.lancer(self: Regie, tir: Tir, depart: Vector3, cible: Vector3, source: Attachment?, ampleur: number)
	local d = cible - depart
	if d.Magnitude < 0.05 then
		return
	end
	local ecartMax = math.clamp(d.Magnitude * ampleur, 0.05, 3)
	tir.source = source
	tir.a.WorldCFrame = CFrame.lookAt(depart, cible)
	tir.b.WorldPosition = cible
	tir.trait.amplitude = Vector3.new(ecartMax, ecartMax, 0)
	tir.debut = self.temps
	tir.prochaine = 0
	tir.actif = true
end

function Regie.etincelles(self: Regie, attache: Attachment, texture: string, couleur: Color3, vitesse: number, taille: number): ParticleEmitter
	local p = Instance.new("ParticleEmitter")
	p.Name = "Etincelles"
	p.Enabled = false
	p.Rate = 0
	p.Texture = if texture ~= "" then texture else "rbxasset://textures/particles/sparkles_main.dds"
	p.Lifetime = NumberRange.new(0.12, 0.3)
	p.Speed = NumberRange.new(vitesse * 0.4, vitesse)
	p.SpreadAngle = Vector2.new(70, 70)
	p.Drag = 5
	p.Acceleration = Vector3.new(0, -14, 0)
	p.Orientation = Enum.ParticleOrientation.VelocityParallel
	p.Rotation = NumberRange.new(-90, -90) -- le haut de l'image va devant
	p.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, taille), NumberSequenceKeypoint.new(1, 0) })
	p.Color = ColorSequence.new(Color3.new(1, 1, 1), couleur)
	p.LightEmission = 1
	p.LightInfluence = 0
	p.Brightness = 4
	p.Parent = attache
	table.insert(self.instances, p)
	return p
end

function Regie.flash(self: Regie, attache: Attachment, couleur: Color3, taille: number): ParticleEmitter
	local p = Instance.new("ParticleEmitter")
	p.Name = "Flash"
	p.Enabled = false
	p.Rate = 0
	p.Texture = "rbxasset://textures/particles/explosion01_implosion_main.dds" -- rond doux livré avec Roblox
	p.Lifetime = NumberRange.new(0.06, 0.09)
	p.Speed = NumberRange.new(0, 0)
	p.LockedToPart = true
	p.Rotation = NumberRange.new(0, 360)
	p.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, taille * 0.4), NumberSequenceKeypoint.new(0.3, taille), NumberSequenceKeypoint.new(1, taille * 0.7) })
	p.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.1), NumberSequenceKeypoint.new(1, 1) })
	p.Color = ColorSequence.new(couleur)
	p.LightEmission = 1
	p.LightInfluence = 0
	p.Brightness = 4
	p.Parent = attache
	table.insert(self.instances, p)
	return p
end

function Regie.avancer(self: Regie, dt: number)
	if self.fini then
		return
	end
	self.temps += dt
	local t = self.temps
	for i = #self.attente, 1, -1 do
		local e = self.attente[i]
		if e and t >= e.quand then
			table.remove(self.attente, i)
			e.faire()
		end
	end
	for _, g in self.groupes do
		if g.intensite <= 0 then
			for _, trait in g.traits do
				trait:regler(0)
			end
		elseif t >= g.prochaine then
			g.prochaine = t + hasard:NextNumber(g.min, g.max)
			if g.avant then
				g.avant()
			end
			for _, trait in g.traits do
				trait:dessiner()
				trait:regler(g.intensite, g.trous > 0 and hasard:NextNumber() < g.trous)
			end
		end
	end
	for _, l in self.lampes do
		if t >= l.prochaine then
			l.prochaine = t + hasard:NextNumber(0.05, 0.12)
			l.alea = hasard:NextNumber(0.8, 1.1)
		end
		local reste = if l.pointe > 0 then math.clamp(1 - (t - l.debut) / l.duree, 0, 1) else 0
		if reste <= 0 then
			l.pointe = 0
		end
		local brillance = l.base * (l.force * l.alea + l.pointe * reste)
		if l.lumiere.Brightness ~= brillance then
			l.lumiere.Brightness = brillance
			l.lumiere.Enabled = brillance > 0
		end
	end
	for _, tir in self.tirs do
		if tir.actif then
			local age = (t - tir.debut) / tir.duree
			if age >= 1 then
				tir.actif = false
				tir.trait:regler(0)
			else
				if tir.source then
					tir.a.WorldCFrame = CFrame.lookAt(tir.source.WorldPosition, tir.b.WorldPosition)
				end
				if t >= tir.prochaine then
					tir.prochaine = t + 0.035
					tir.trait:dessiner()
				end
				tir.trait:regler(1 - age * age)
			end
		end
	end
end

-- Oublie ce qui était prévu et éteint les tirs en cours.
function Regie.calmer(self: Regie)
	table.clear(self.attente)
	for _, tir in self.tirs do
		tir.actif = false
		tir.trait:regler(0)
	end
	for _, l in self.lampes do
		l.pointe = 0
	end
end

-- Nombre de Beams, lumières et émetteurs créés.
function Regie.compter(self: Regie): { beams: number, lumieres: number, emetteurs: number }
	local beams, emetteurs = 0, 0
	local function un(trait: Trait)
		for _, tr in trait.troncons do
			beams += if tr.gaine then 2 else 1
		end
		for _, branche in trait.branches do
			beams += #branche
		end
	end
	for _, g in self.groupes do
		for _, trait in g.traits do
			un(trait)
		end
	end
	for _, tir in self.tirs do
		un(tir.trait)
	end
	for _, i in self.instances do
		if i:IsA("ParticleEmitter") then
			emetteurs += 1
		end
	end
	return { beams = beams, lumieres = #self.lampes, emetteurs = emetteurs }
end

function Regie.detruire(self: Regie)
	if self.fini then
		return
	end
	self.fini = true
	for _, c in self.connexions do
		c:Disconnect()
	end
	for _, g in self.groupes do
		for _, trait in g.traits do
			trait:detruire()
		end
	end
	for _, tir in self.tirs do
		tir.trait:detruire()
	end
	for _, i in self.instances do
		i:Destroy()
	end
	table.clear(self.connexions)
	table.clear(self.groupes)
	table.clear(self.lampes)
	table.clear(self.tirs)
	table.clear(self.instances)
	table.clear(self.attente)
end

local Arc = {}

-- Trouve le centre et l'échelle de l'arme grâce à une grande pièce fixe, puis ouvre la régie.
function Arc.regie(modele: Instance, reference: Reference, apparence: Apparence, options: OptionsCommunes): Regie
	assert(not RunService:IsRunning() or RunService:IsClient(), "[effets-elec] à lancer dans un LocalScript, pas sur le serveur")
	local piece = trouverPiece(modele, reference.piece)
	assert(piece, `[effets-elec] pièce {reference.piece} introuvable dans {modele.Name}`)
	local echelle = options.echelle or piece.Size.Magnitude / reference.taille.Magnitude
	-- « Racine » : pièce invisible posée au centre de l'arme par Montage.luau. Sinon, déduit de la grande pièce.
	local racine = modele:FindFirstChild("Racine")
	local repere: CFrame
	if options.repere then
		repere = options.repere
	elseif racine and racine:IsA("BasePart") then
		repere = racine.CFrame
	else
		repere = piece.CFrame * CFrame.new(-reference.centre * echelle)
		local rapport = piece.Size / reference.taille
		if math.abs(rapport.X / rapport.Z - 1) > 0.05 or math.abs(rapport.Y / rapport.Z - 1) > 0.05 then
			warn(`[effets-elec] {reference.piece} n'a pas les proportions attendues (pièce tournée à l'import ?) : donner options.repere`)
		end
	end
	local regie = setmetatable({
		modele = modele,
		repere = repere,
		echelle = echelle,
		secours = piece,
		apparence = apparence,
		parentTir = options.parentTir or workspace,
		temps = 0,
		fini = false,
		groupes = {},
		lampes = {},
		tirs = {},
		instances = {},
		connexions = {},
		attente = {},
	} :: DonneesRegie, Regie)
	table.insert(regie.connexions, modele.Destroying:Connect(function()
		regie:detruire()
	end))
	if not options.manuel then
		table.insert(regie.connexions, RunService.PreRender:Connect(function(dt: number)
			regie:avancer(dt)
		end))
	end
	return regie
end

return Arc
