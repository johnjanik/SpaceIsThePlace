"""plan.py   the batches of the second round on the names: pages, names, IDs for new sections, directions.

Run it to see which batches are published and which are open. The other scripts import it.
"""

import collections, functools, json, os, pathlib, re, shutil, subprocess, sys, tempfile

D = pathlib.Path(__file__).resolve().parent  # this folder
ROOT = D.parents[1]  # the repository
WORK = D / 'work'  # everything that can be made again, ignored by git
BASE = '5508b0b1cc03e97970ad180da24e6c58d55f4ae8520f930514c1893fbb3200b2'  # the commit before the first publication
R = WORK / 'base'  # its docs and data. Reasons, point numbers and quoted words of all batches refer to this text


def git(*args):
    return subprocess.check_output(['git', *args], cwd=D, text=True)


def provide_base():
    """Extract docs and data of the base commit once. A clone with a short history fetches the commit first."""
    if R.exists():
        return
    if subprocess.run(['git', 'cat-file', '-e', BASE + '^{commit}'], cwd=D, stderr=subprocess.DEVNULL).returncode:
        git('fetch', '-q', 'origin', BASE)
    WORK.mkdir(exist_ok=True)
    fresh = tempfile.mkdtemp(dir=WORK)
    tar = subprocess.check_output(['git', 'archive', BASE, 'docs', 'data'], cwd=git('rev-parse', '--show-toplevel').strip())
    subprocess.run(['tar', '-x', '-f', '-', '-C', fresh], input=tar, check=True)
    try:
        os.rename(fresh, R)
    except OSError:  # another process was faster
        shutil.rmtree(fresh)


def published(path=D / 'published.txt'):
    """Batch -> date, in the order of publication."""
    lines = pathlib.Path(path).read_text(encoding='utf8').splitlines()
    return dict(line.split() for line in lines if line and not line.startswith('#'))


def file(batch, second=False):
    """The author's file or the second reader's file of a batch."""
    return D / 'batches' / (batch + ('.second' if second else '') + '.json')


@functools.lru_cache(None)
def msc():
    """MSC2020 code -> title, read once from the PDF in docs/ with pdftotext (package poppler)."""
    store = WORK / 'msc.json'
    if not store.exists():
        if not shutil.which('pdftotext'):
            sys.exit('pdftotext is missing. It is in the package poppler or poppler-utils.')
        text = subprocess.check_output(
            ['pdftotext', '-layout', R / 'docs/msc2020_mathematics_subject_classification_system.pdf', '-'], text=True
        )
        codes, last = {}, None
        for line in text.splitlines():
            g = re.match(r'\s*(\d\d[A-Z]\d\d|\d\d[A-Z]xx|\d\d-XX|\d\d-\d\d)\s+(.*\S)', line)
            if g:
                last = g[1]
                codes[last] = g[2]
            elif last and line.strip() and len(codes[last]) < 400:
                codes[last] += ' ' + line.strip()
        store.write_text(json.dumps(codes, ensure_ascii=False, indent=0), encoding='utf8')
    return json.loads(store.read_text(encoding='utf8'))


provide_base()
X = [json.loads(l) for l in open(R / 'data/review/crosswalk.jsonl', encoding='utf8') if l.strip()]
OPEN = {x['key']: x for x in X if x['resolution'] in ('partial', 'ambiguous')}
AUTO = [k for k in OPEN if re.fullmatch(r'Q04-\d{3}#fl\d\d', k)]  # they repeat a whole heading and follow the names in it
B = {}


def batch(id, title, pages, keys, new, focus):
    B[id] = dict(title=title, pages=pages.split(), keys=keys.split(), new=new, focus=focus)


batch(
    'A01',
    'Sets, incidence, orders and general topology',
    'OBJECTS_01_CELLS OBJECTS_01_INCIDENCE OBJECTS_01_ORDER OBJECTS_01_SETS OBJECTS_02_COMPACT OBJECTS_02_LOCALES OBJECTS_02_LOCAL OBJECTS_02_SEPARATION OBJECTS_02_ORDER',
    'O01-004#k04 O01-005#k05 O01-006#k06 O01-008#k08 O01-012#k12 O01-013#k13 O01-015#k15 O01-016#k16 O01-020#k20 O02-018#p18 O02-019#p19 O02-020#p20 O02-023#p23 Q04-003#graphs Q04-003#trees',
    'K22 K23 P25 P26',
    'K12 and K15 lose the word finite where no row uses it. K08 defines cubical sets for a chosen category of cubes and says what each common choice adds. K20 names each usage of the word domain with its condition and the implications between them, each with a counterexample to the converse. K05 also defines a tree. The other meanings of the word points have rows of their own (Q05-001 to Q05-011), so say in K04 which review defines which.',
)
batch(
    'A02',
    'Classifying spaces, bundles, smooth and generalized smooth spaces',
    'OBJECTS_03_CLASSIFIERS OBJECTS_03_INVARIANTS OBJECTS_03_STABLE OBJECTS_04_BUNDLES OBJECTS_04_FOLIATIONS OBJECTS_04_MANIFOLDS OBJECTS_04_SMOOTH CLASSIFIERS_01_TOPOLOGY SUPPLEMENTAL_08_TOPOLOGY',
    'O03-005#d05 O03-006#d06 Q01-005#cl05 Q01-006#bundles Q01-006#classifier X08-007#b01 X08-015#sx17 O04-004#l04 O04-005#branching-manifolds O04-005#branching-spaces O04-006#branching-spacetimes O04-006#topology-change O04-009#l09 O04-011#l11 O04-012#l12 O04-013#l13 O04-022#l22 O15-011#st11 Q04-005#orbifolds',
    'D10 D11 L24 L25 L26',
    'CL06 gets every topological group with numerable bundles and the bundle of Milnor, and says where paracompact bases enter (tex:372-373). CL05 and SX17 get ranks one and two. L22 gets connections on a fiber bundle without structure group (Ehresmann). L11 and L12 get generators of negative degree. The comparison of topological, PL and smooth manifolds (tex:721-731) needs a place in L01 to L03 or a section of its own. O04-005#branching-manifolds waits for the author: see that each of its readings has a definition.',
)
batch(
    'A03',
    'Metric and measured geometry, probability and information',
    'OBJECTS_05_COMPARISON OBJECTS_05_HOMOGENEOUS OBJECTS_05_METRICS OBJECTS_05_TENSORS OBJECTS_06_INFORMATION OBJECTS_06_MEASURES OBJECTS_06_STATES OBJECTS_06_TRANSPORT CLASSIFIERS_03_GROWTH CLASSIFIERS_03_SPACES',
    'O05-002#g02 O05-003#g03 O05-006#g06 O05-008#g08 O05-014#g14 O05-015#heisenberg O05-016#g16 O06-002#i02 O06-003#i03 O06-004#i04 O06-005#i05 O06-008#i08 O06-010#i10 Q03-009#zd09 Q03-012#zd12 Q03-012#zd24',
    'G20 G21 I15 I16',
    'R03b has the two sentences for ZD09 and ZD12 ready. O05-016 waits for the author: G16 should define each reading (metric, Riemannian or connection, Lorentzian, Finsler, horizontal). An infinite-dimensional Gaussian measure and an abstract Wiener space may need a section of their own.',
)
batch(
    'A04',
    'Affine, projective, conformal, CR and convex geometry',
    'OBJECTS_07_AFFINE OBJECTS_07_BOUNDARIES OBJECTS_07_CONFORMAL OBJECTS_07_CONVEX CLASSIFIERS_08_CLASSICAL',
    'O07-001#affine O07-001#projective O07-002#projective O07-004#j04 O07-005#j05 O07-006#j06 O07-007#j07 O07-008#j08 O07-009#j09 O07-010#j10 O07-011#j11 Q08-004#convex-spaces',
    'J14 J15 J16',
    'The manuscript uses ℍP³ (tex:679), projective Hilbert spaces (tex:1045) and 𝕆P² (tex:682). Projective planes from incidence axioms need the theorem that separates them from planes over a skew field. J11 needs k-planes, kinematic formulas and the Radon transform or a section of their own (tex:184-185). Q08-004 waits for the author: define both readings.',
)
batch(
    'A05',
    'Special holonomy, generalized geometry and stratified spaces',
    'OBJECTS_08_INTEGRABILITY OBJECTS_08_POISSON OBJECTS_08_GENERALIZED OBJECTS_08_HERMITIAN OBJECTS_08_HOLONOMY OBJECTS_09_QUOTIENTS OBJECTS_09_SINGULARITIES OBJECTS_09_STRATA CLASSIFIERS_02_COMPATIBILITY CLASSIFIERS_02_FRAMES CLASSIFIERS_02_HOLONOMY',
    'O08-011#n11 X08-038#n11 X08-042#n11 Q04-010#calabi-yau O08-023#n23 O08-024#generalized-complex O08-024#generalized-kahler O08-025#n25 O09-002#v02 O09-003#v03 O09-004#v04 O09-005#v05 O09-006#v06',
    'N29 N30 V07',
    'tex:741-742 lets the name Calabi–Yau run from c₁ = 0 to exact SU(n) holonomy on purpose. N11 should state each convention with hypotheses, the implications between them and an example that separates each pair (Enriques surface, bielliptic surface, torus, hyperkähler manifold, a nonprojective K3 surface). Then the name is defined at the generality of the manuscript. N23 gets the general definition with the class of an exact Courant algebroid, N24 and N28 the twist.',
)
batch(
    'A06',
    'Dimension three: model geometries, knots and surgery',
    'CLASSIFIERS_04_LOW',
    'Q04-003#trefoil Q04-005#knot-complements Q04-005#thurston X08-020#fl05 X08-021#g10 X08-023#fl05 X08-024#fl05 X08-025#w01 X08-027#fl05 X08-028#complement X08-028#knot X08-029#fl05',
    'SX23 SX24 SX25 SX26 SX27 SX28',
    'New sections on the page SUPPLEMENTAL_08_THREE. One section at X08-020 defines a model geometry and has a table of all eight with group, stabilizer, invariant metric and one closed quotient each. The rows X08-021 to X08-027 need sections only where that table does not suffice. A section at X08-028 defines knots, isotopy, exterior, knot group and the fibration, and proves or cites the comparison of SL₂(ℤ)∖SL₂(ℝ) with the trefoil complement (tex:758-761). A section at X08-029 defines Dehn surgery with slopes, linking numbers and one computed example.',
)
batch(
    'A07',
    'Complex surfaces, threefolds, exotic spheres and lattices',
    'CLASSIFIERS_04_MIDDLE CLASSIFIERS_04_PHYSICS',
    'Q04-006#hopf Q04-006#instantons Q04-006#kodaira-thurston X08-033#hopf X08-034#kodaira-thurston X08-035#primary-kodaira X08-039#fl08 X08-040#fl08 Q04-008#quintic Q04-009#exotic-spheres Q04-009#octonionic Q04-007#higher-moduli Q04-017#moduli',
    'SX30 SX31 SX32 SX33 SX34 SX35 SX36',
    'New sections on the page SUPPLEMENTAL_08_COMPLEX: Hopf surfaces (X08-033), the Kodaira–Thurston manifold (X08-034), primary Kodaira surfaces (X08-035), rigid Calabi–Yau threefolds with one worked example (X08-039), the quintic threefold with its Euler number (X08-040). Gravitational instantons and exotic 7-spheres need a definition in a new section at a fitting row or a paragraph in FL06 and FL09. Q04-007#higher-moduli and Q04-017#moduli wait for the author: see that each reading is defined.',
)
batch(
    'A08',
    'Algebraic varieties, surfaces, groups and schemes',
    'OBJECTS_10_GROUPS OBJECTS_10_INCIDENCE OBJECTS_10_LIMITS OBJECTS_10_SCHEMES OBJECTS_10_SURFACES OBJECTS_10_VARIETIES CLASSIFIERS_03_MODULI',
    'O10-003#elliptic O10-003#enriques O10-003#general-type O10-003#k3 O10-003#rational O10-003#ruled O10-003#surfaces O10-006#y06 O10-007#y07 O10-008#y08 O10-010#projective O10-011#y11 O10-013#y13 O10-014#y14 O10-016#y16 O10-017#y17 O11-002#y06 Q04-002#artin-ring Q04-006#k3 X08-036#y24 Q04-011#varieties Q04-021#varieties Q03-007#zd07 Q04-001#virtual',
    'Y29 Y30 Y31 ZD26',
    'One sentence per class of surfaces for an arbitrary base field, with the point where the complex case differs (characteristic two for Enriques, forms over ℝ for rational and ruled). O10-003#surfaces needs the general notion and the place of the seven classes in the classification. Y24 also gets compact complex K3 surfaces (tex:744). ZD07 gets the perfect obstruction theory. Y06 and Y07 get group schemes that need not be smooth. An Artinian scheme needs a definition, in Y01, Y21 or a new section.',
)
batch(
    'A09',
    'Lie groups, flags, buildings and roots',
    'OBJECTS_11_BUILDINGS OBJECTS_11_DUALITY OBJECTS_11_FLAGS OBJECTS_11_GROUPS OBJECTS_11_ROOTS CLASSIFIERS_04_EXCEPTIONAL',
    'O11-001#spin7 O11-003#w03 O11-004#w04 O11-005#w05 O11-006#w06 O11-007#buildings O11-007#trees O11-008#coxeter O11-008#dynkin O11-009#w09 O11-010#w10 O11-011#w11 O11-013#compact O11-013#noncompact Q04-003#bruhat-tits Q04-015#exceptional Q04-016#homogeneous-varieties Q04-019#algebraic Q04-019#e6 Q04-019#e7 X08-060#w18 X08-061#w18',
    'W19 W20 W21',
    'The affine Weyl group, affine root systems, nonreduced systems and Coxeter groups of any type are used by W07 and K14 and have no definition. One new section on affine Weyl groups may serve W07 to W10 and W15 at once. The four components for E₆ and E₇ wait for the author: W18 should define both compact groups of each type, so that one word settles them.',
)
batch(
    'A10',
    'Arithmetic models and analytic spaces',
    'OBJECTS_12_COVERS OBJECTS_12_FIELDS OBJECTS_13_CURVES OBJECTS_12_MODELS OBJECTS_12_POINTS OBJECTS_12_QUOTIENTS OBJECTS_13_AFFINOIDS OBJECTS_13_CLASSICAL OBJECTS_13_DESCENT OBJECTS_13_PERFECTOID OBJECTS_13_PERIODS CLASSIFIERS_05_TESTS',
    'O12-001#curves O12-001#surfaces O12-002#u02 O12-005#u05 O12-006#u21 O12-007#u07 O12-015#closed O13-001#real O13-002#z02 O13-003#spaces O13-003#spectra O13-005#z05 O13-006#z06 O13-011#z11 Q04-005#arithmetic-threefolds Q05-003#adic-space Q05-003#berkovich-space Q05-003#pr05 X10-011#ma08',
    'U22 U23 U24 Z21 Z22 Z23',
    'The minimal regular, semistable, Weierstrass and Néron models of a curve over an arithmetic base have no review, a new section at O12-004 would define them. The Berkovich spectrum of a Banach ring needs its definition with ℤ as example (Z14 or a new section). O12-007 and X10-011 also cover other structure semirings. A Griffiths domain needs its general definition in Z11.',
)
batch(
    'A11',
    'Tropical, logarithmic and absolute geometry, stacks and orbifold curves',
    'OBJECTS_14_ABSOLUTE OBJECTS_14_CONES OBJECTS_14_LOG OBJECTS_14_TROPICAL OBJECTS_15_ALGEBRAIC OBJECTS_15_GERBES OBJECTS_15_GROUPOIDS OBJECTS_15_ORBIFOLDS OBJECTS_15_TOPOI CLASSIFIERS_05_DESCENT',
    'O14-001#dg01 O14-002#dg02 O14-003#dg03 O14-004#dg04 O14-005#dg05 O14-006#dg06 O14-008#dg08 O14-009#dg09 O14-010#dg10 O14-011#dg11 O15-007#stacks O15-008#st08 O15-009#st09 O15-010#curves O15-012#st12 O15-013#st13 O15-014#st14 Q04-003#intervals Q04-004#weighted-lines Q04-005#seifert X08-018#st08 X10-015#dg11',
    'DG18 DG19 ST24 ST25 ST26',
    'A new section on stacky curves with a finite set of points and chosen isotropy orders would serve O15-008, O15-010, Q04-004 and X08-018. Tropical cycles and abstract tropical curves need a definition. O14-011 waits for the author: define each reading, or name the review that does. X10-015 names an open problem (tex:124-126, tex:1254-1258): say exactly what is asked and what the two models give, it may stay open.',
)
batch(
    'A12',
    'Derived, spectral and condensed geometry, descent and tests',
    'OBJECTS_16_ANALYTIC OBJECTS_16_CONDENSED OBJECTS_16_DERIVED OBJECTS_16_OPERATIONS OBJECTS_16_SPECTRAL CLASSIFIERS_03_DEGREES',
    'O16-001#dc01 O16-002#dc02 O16-004#dc04 O16-006#dc06 O16-008#dc08 O16-010#dc10 X04-001#dc07 X04-002#dc10 X01-005#st15 X01-006#dc07 Q04-001#derived-algebras Q04-001#graded-algebras X05-009#sx07 X05-024#dy10',
    'DC20 DC21 SX40 SX41 SX42 ZD27',
    'DC01 and DC02 lose the base field: nothing in their tables uses it. The head of the page follows. T34 stands on a page of A22, so write a note for it. Descent of a coefficient category with its operations (tex:475) and general sites of test objects need sections on the page SUPPLEMENTAL_01_DESCENT, at X01-005 and X01-006. X05-009 (duality) and X05-024 (fibration) wait for the author: each reading that tex:422-427 can mean should have a definition somewhere, a new section on the page SUPPLEMENTAL_05_MEANINGS may collect the readings with one definition and one example each.',
)
batch(
    'A13',
    'Moduli of sheaves, bundles, curves and local systems',
    'OBJECTS_17_CURVES OBJECTS_17_FUNCTORS OBJECTS_17_GAUGE OBJECTS_17_POLARIZED OBJECTS_17_SYSTEMS CLASSIFIERS_01_COEFFICIENTS CLASSIFIERS_01_MODULI CLASSIFIERS_01_SHTUKAS CLASSIFIERS_04_GENERAL',
    'O17-001#spaces O17-002#md02 O17-003#md03 O17-004#schemes O17-004#stacks O17-006#higgs O17-006#instanton O17-010#fourfolds O17-010#k3-surfaces O17-011#md11 O17-013#md19 Q01-011#cl11 Q01-011#cl17 Q01-012#cl12 Q01-012#cl18 Q01-012#cl19 Q01-013#cl13 Q01-013#cl22 Q01-014#cl14 Q04-006#polarized-k3 Q04-010#fourfold-stacks Q04-010#higher-shimura Q04-021#classifiers Q04-021#moduli Q04-022#moduli Q07-006#local-systems',
    'MD23 MD24 MD25 CL23 CL24',
    'Hilbert, Quot and Picard functors are defined over any locally Noetherian base with their hypotheses and the point where representability needs more. Higgs bundles, flat bundles and local systems get other reductive groups, punctures and higher-dimensional bases. The general notion of a classifier (tex:363-383), an object that represents a moduli problem up to a named equivalence, needs its own section. O17-013 and Q07-006 wait for the author: all three versions are defined, say so.',
)
batch(
    'A14',
    'Automorphic quotients, Shimura varieties, spectral constructions and Langlands rows',
    'OBJECTS_18_SHTUKAS OBJECTS_18_HECKE OBJECTS_18_MODULAR OBJECTS_18_SHIMURA OBJECTS_18_LOCAL CLASSIFIERS_06_ARITHMETIC CLASSIFIERS_06_GEOMETRY CLASSIFIERS_06_REALIZATIONS CLASSIFIERS_06_SPECTRAL CLASSIFIERS_07_ARITHMETIC CLASSIFIERS_07_DUALITIES CLASSIFIERS_07_GEOMETRIC CLASSIFIERS_10_AUTOMORPHIC CLASSIFIERS_10_GEOMETRIC CLASSIFIERS_10_SCALING',
    'O18-001#am01 O18-003#am03 O18-004#stacks O18-004#surfaces O18-005#varieties Q04-004#modular-curves Q04-006#hilbert-stack Q04-006#hilbert-surface Q04-008#siegel X10-008#a11 X10-021#sc01 X10-024#sc01 X10-026#sc01 Q10-001#explicit-formulas Q10-001#gl1 Q06-009#half-twist Q07-002#hecke-polynomial Q07-002#twisted-converse Q07-003#excursion Q07-006#de-rham Q07-007#four-marked-points Q07-008#global-twist Q07-008#local-whittaker',
    'AM18 AM19 SC15 SX50 SX51 SX52',
    'LI02 is cited by claims that outside reviewers read. Leave LI02 as it is and put what is missing into a note. The coarse Siegel variety Sp₂g(ℤ)∖ℌ_g (tex:935-936), the curves and stacks of Γ₁(N) and of any congruence subgroup, and Hilbert modular surfaces with level need definitions. X10-021, X10-024 and X10-026 are general facts of operator theory: the spectral theorem with its three parts, Stone’s theorem and the classical Berry–Keating Hamiltonian (a new page SUPPLEMENTAL_10_SPECTRA if needed). The eight Q06 and Q07 components are restricted statements of the chart packets: decide whether the review they point to defines what they name, and resolve them with the restriction as part of the name if it does.',
)
batch(
    'A15',
    'Quantum spaces and deformations',
    'OBJECTS_19_DEFORMATIONS OBJECTS_19_QUANTUM',
    'O19-007#nq07 O19-009#higher-spheres O19-009#three-spheres O19-010#quantum-spheres O19-015#nq15 O19-016#quantum-g2 O19-020#nq20 O19-021#nq21 O19-023#nq23 Q04-005#podles Q04-006#moyal Q04-009#quantum-g2 Q04-010#nc-eight X08-019#nq15',
    'NQ25 NQ26 NQ27 NQ28',
    'NQ21 gets the general definition of a Hopf algebra with its maps. NQ15 gets the whole Podleś family. NQ20 to NQ22 should define each usage of the name quantum group, O19-020 waits for the author. The three-parameter 3-spheres of Connes and Dubois-Violette and the q-deformed odd spheres of Vaksman and Soibelman need a definition or a section. ℝ⁴_θ (tex:658) is written for two planes: define both.',
)
batch(
    'A16',
    'Noncommutative spaces from categories, foliations and dynamics',
    'OBJECTS_19_CATEGORIES OBJECTS_19_DYNAMICS',
    'O19-001#nq01 O19-002#nq02 O19-003#nq03 O19-008#nq08 O19-011#foliation O19-011#groupoid O19-012#nq12 O19-013#r04 O19-017#calabi-yau O19-017#k3 O19-018#nq18 O19-019#nq19 X03-004#st03 Q04-003#crossed-product Q04-005#foliation Q04-006#nc-k3 Q04-008#landau-ginzburg Q04-008#nc-threefolds Q04-008#quantum-calabi-yau',
    'NQ30 NQ31 NQ32 NQ33 NQ34',
    'The full and the reduced C*-algebra of a locally compact groupoid with Haar system need a section (O19-011), with foliation algebras and crossed products as cases, the non-Hausdorff case included (Connes). NQ13 gets crossed products by any locally compact group, full and reduced, and the von Neumann version. Calabi–Yau categories and algebras of any dimension need a definition (O19-017), and general pairs (X,W) for NQ18. Q04-008#nc-threefolds waits for the author: define each reading.',
)
batch(
    'A17',
    'Operator algebras, spectral triples and their representations',
    'OBJECTS_20_ALGEBRAS OBJECTS_20_ARITHMETIC OBJECTS_20_COHOMOLOGY OBJECTS_20_FACTORS OBJECTS_20_SPECTRAL CLASSIFIERS_05_REPRESENTATIONS CLASSIFIERS_03_RANKS',
    'O20-005#os05 O20-006#os06 O20-007#os07 O20-008#os08 O20-009#os09 O20-010#cyclic O20-010#hochschild X03-005#pr12 X03-006#pr13 X03-007#pr14 X03-008#os07 X03-009#os05 X03-010#os18 X09-014#os15 X09-017#os16 Q05-008#noncommutative-space Q05-008#pr12 Q05-008#pr13 Q05-008#pr14 Q05-009#pr15',
    'OS22 OS23 OS24 PR18 PR19',
    'OS05 and OS06 get the definition of a semifinite spectral triple for an algebra that may lack a unit, with the unital triples as a case. PR12 and PR13 get nonunital algebras. Cyclic cohomology of a general algebra with S, periodicity and the pairing with K₀, and measured groupoids, need sections of their own. OS15 gets the modular flow of a weight, OS14 or OS15 the invariant T(M). Q05-008#noncommutative-space stays ambiguous on purpose (tex:806): each reading must have a definition.',
)
batch(
    'A18',
    'Dynamics and infinite-dimensional manifolds',
    'OBJECTS_21_FLOWS OBJECTS_21_LIMITS OBJECTS_21_MANIFOLDS OBJECTS_21_MAPPINGS OBJECTS_21_SYSTEMS',
    'O21-002#dy02 O21-004#dy04 O21-005#dy05 O21-006#dy06 O21-007#dy07 O21-009#convenient O21-009#frechet O21-010#dy10 O21-011#dy11 O21-012#dy12 Q04-022#frechet Q04-022#hilbert Q04-022#loop Q04-022#mapping',
    'DY23 DY24 DY25',
    'DY04 to DY06 work one example each and need the general definitions: inverse limits of circles and expanding attractors, subshifts of every kind, measure-preserving and nonsingular actions. DY07, DY09 and DY17 need manifolds modeled on a Hilbert, Fréchet or convenient space with their maps. DY10 to DY12 need the regularity classes of paths, loops and maps.',
)
batch(
    'A19',
    'Motives and their realizations',
    'OBJECTS_22_MOTIVES OBJECTS_22_SITES CLASSIFIERS_11_COEFFICIENTS',
    'O22-001#artin O22-002#ma02 O22-003#chow O22-003#mixed O22-004#ma04 O22-008#arithmetic Q04-002#motives Q05-010#motivic-geometry Q05-010#pr16 X02-005#ac05 X07-013#ac07 X07-017#integral-lattices X08-017#h1e',
    'MA26 MA27 MA28 SX60 SX61',
    'MA12 is cited by claims that outside reviewers read. Leave MA12 as it is and put what is missing into a note. MA01 and MA03 get any base field and coefficients in a field of characteristic zero, with rank one characters of any order (tex:1004-1005). MA02 gets mixed Tate motives, MA04 a general base and the operations between bases. The motivic Galois group of a neutral Tannakian category of motives and its dependence on the fiber functor (tex:458-460), the Archimedean factors of a Hodge structure with conjugation, and integral structures on realizations (tex:1273, tex:1385) need definitions.',
)
batch(
    'A20',
    'The absolute program and arithmetic Gaussian geometry',
    'OBJECTS_22_ABSOLUTE OBJECTS_22_GAUSSIAN OBJECTS_22_SHTUKAS CLASSIFIERS_11_BASE CLASSIFIERS_11_DIFFERENTIAL',
    'O22-007#a12 Q06-021#a12 Q07-010#absolute-geometry Q07-010#shtukas-over-spec-z Q11-001#ma10 Q11-002#ma10 Q11-003#ma10 Q11-004#ma10 Q11-005#ma10 Q11-006#ma10 X10-030#a12 X10-032#arithmetic-gaussian-geometry X10-034#i03 X10-035#weighted-chains X10-040#ma23 X10-041#ac02 X10-042#ac04 X10-043#ac05 X10-045#ma25',
    'MA30 MA31 AC13',
    'These names stand for a proposal of the manuscript. Read tex:1192-1290 and tex:1370-1400 first. A name is defined as soon as a review says which data and which conditions the proposed object has to have, also when nobody has constructed it: then the status is resolved and the text says that existence is open. If the conditions themselves are not fixed, the name stays open, and the reason says which choice is missing. Do not invent a definition that the manuscript does not support.',
)
batch(
    'A21',
    'Physics, gravity and horizons',
    'CLASSIFIERS_08_CORRESPONDENCES CLASSIFIERS_08_DUALITIES CLASSIFIERS_08_GRAVITY CLASSIFIERS_08_QUANTUM CLASSIFIERS_09_MODULAR CLASSIFIERS_09_GRAVITY CLASSIFIERS_09_SEMIFINITE SUPPLEMENTAL_05_RELATIONS SUPPLEMENTAL_06_AUTOMORPHIC SUPPLEMENTAL_10_CONJECTURES',
    'Q08-012#configuration-spaces Q08-012#quantum-field-theory Q08-016#string-theory Q08-018#m-theory Q08-019#categorical Q08-019#discrete Q08-019#noncommutative Q08-019#quantum-gravity X09-018#ft11 X09-019#ft11 X09-020#ft09 X09-021#ft10 X09-032#m-theory X05-025#dg04 X05-026#sx10',
    'SX70 SX71 SX72 SX73 SX74',
    'New sections on the page SUPPLEMENTAL_09_GRAVITY: the static patch of de Sitter space with its horizon and temperature (X09-020), the ADM energy with falloff conditions (X09-021), the Bekenstein–Hawking entropy of a stationary black hole with its area and temperature (X09-019). X09-018 follows from FT11. String theory, M-theory and quantum gravity have no mathematical definition: say which parts are defined where and keep them open with that reason. X05-025 (boundary) and X05-026 (compactification) wait for the author: each reading needs a definition, and the compactification of a field theory on a compact space has none yet.',
)
batch(
    'A22',
    'The family rows',
    'FAMILIES_01_15 FAMILIES_16_30 FAMILIES_31_45',
    ' '.join(k for k in OPEN if k.startswith('T')),
    '',
    'Every family table works one model. Each family gets a line “**Range.** …” above its table that defines the wider class the family name stands for: its objects, its maps, its notion of sameness and the reviews that work the other members. R02b has a sentence for most of them, quoted below. T43 has no linked review.',
)
if __name__ == '__main__':
    seen = collections.Counter(k for b in B.values() for k in b['keys'])
    print('open', len(OPEN), 'auto', len(AUTO), 'placed', len(seen))
    print('missing', [k for k in OPEN if k not in seen and k not in AUTO])
    print('twice', [k for k, n in seen.items() if n > 1])
    print('unknown', [k for k in seen if k not in OPEN])
    pages = collections.Counter(p for b in B.values() for p in b['pages'])
    real = {
        p.stem for p in (R / 'docs').glob('*_[0-9][0-9]_*.md') if p.name.startswith(('FAMILIES', 'OBJECTS', 'CLASSIFIERS', 'SUPPLEMENTAL'))
    }
    print('pages twice', [p for p, n in pages.items() if n > 1])
    print('no such page', [p for p in pages if p not in real])
    print('unowned', sorted(real - set(pages)))
    done = published(sys.argv[1]) if sys.argv[1:] else published()
    for i, b in B.items():
        state = (
            'published ' + done[i]
            if i in done
            else 'two readings' if file(i, True).exists() else 'one reading' if file(i).exists() else 'open'
        )
        print(f"{i} {len(b['keys']):3} names  {state:20} {b['title']}")
