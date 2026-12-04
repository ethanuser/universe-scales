// Procedural Length models and model decorations. Imported by models.js; the
// relative three.js import resolves to the same module as the page's import map
// and also works under Node for tests.
import * as THREE from '../vendor/three/three.module.min.js';
import { atomicModelMetadata, atomicScenes, atomicVolumeMetadata, nuclearModelMetadata } from './atomic-models.js?v=fa8a8cd775';
import { cosmicModelMetadata, cosmicScenes } from './cosmic-models.js?v=ed1ef5fd83';
import { waveModelMetadata, waveScenes } from './wave-models.js?v=d9360c0030';

import { SCREEN_LINE_PX, labelNode as anchor, screenLine } from './model-overlay-nodes.js?v=ecd7a14690';
import { footballFieldRenderScene } from './football-model.js?v=49d4d954e3';
import { organelleModelMetadata, organelleScenes } from './organelle-models.js?v=2528c1eebb';
import { nearbySpaceModelMetadata, cosmicScenes as nearbySpaceScenes } from './nearby-space-models.js?v=ac35f7b8ae';
import { outerSolarModelMetadata, outerSolarScenes } from './outer-solar-models.js?v=25caba771f';
import { particleScaleMetadata, particleScaleScenes } from './particle-scale-models.js?v=c173684055';
export { SCREEN_LINE_PX, screenLine };

// Distance diagrams (Earth-Moon, AU) get a U-shaped bracket below the two
// bodies: uprights drop from below each center (the listed distances are
// center to center) to a joining line. It is part of the model and rotates with it.
export const BRACKET_DROP = 0.1; // below the larger body, as a fraction of the center distance
export function addDistanceBracket(scene, config) {
    scene.updateMatrixWorld(true);
    const bodies = config.bodies.map(name => {
        const node = scene.getObjectByName(name);
        if (!node) return null;
        // Outline circles keep sub-pixel bodies (Earth beside the Sun) findable.
        Object.assign(node.userData, { label: name, outline: true, sphere: true });
        return { center: node.getWorldPosition(new THREE.Vector3()), radius: node.matrixWorld.getMaxScaleOnAxis() };
    });
    if (bodies.length !== 2 || bodies.some(body => !body)) return;
    const [left, right] = bodies[0].center.x <= bodies[1].center.x ? bodies : [bodies[1], bodies[0]];
    // The listed distances are center to center, so each upright drops from
    // directly below its body's center (starting at the body's lowest point).
    const bottom = Math.min(left.center.y - left.radius, right.center.y - right.radius)
        - BRACKET_DROP * (right.center.x - left.center.x);
    const bracket = new THREE.Group();
    bracket.name = 'distance-bracket';
    for (const body of [left, right]) {
        const top = body.center.y - body.radius;
        bracket.add(screenLine('y', top - bottom, new THREE.Vector3(body.center.x, (top + bottom) / 2, body.center.z)));
    }
    bracket.add(screenLine('x', right.center.x - left.center.x,
        new THREE.Vector3((left.center.x + right.center.x) / 2, bottom, 0)));
    scene.add(bracket);
}

// Pluto's orbit spans about 80 au, the dataset's Solar System diameter.
const AU = 149_597_870_700;

export const proceduralLength = {
    ...atomicModelMetadata,
    ...nuclearModelMetadata,
    ...cosmicModelMetadata,
    ...nearbySpaceModelMetadata,
    ...outerSolarModelMetadata,
    ...particleScaleMetadata,
    ...organelleModelMetadata,
    ...waveModelMetadata,
    'Water Molecule': { id: 'nist-water-molecule', procedural: 'molecule', molecule: 'water',
        geometry: 'mesh', presentation: { reference_size: 2.75 },
        source: 'https://cccbdb.nist.gov/expgeom2x.asp?casno=7732185',
        link_label: 'Model geometry',
        note: 'Gas-phase H2O with oxygen below two hydrogens. NIST gives O–H center distances of 0.958 Å and a 104.4776° H–O–H angle. The listed 2.75 Å is a representative molecular diameter, not an O–H bond length; ball radii and bond rods are illustrative.' },
    'Glucose Molecule': { id: 'pubchem-alpha-d-glucose', procedural: 'molecule', molecule: 'glucose',
        geometry: 'mesh', presentation: { reference_size: 10,
            pre_rotation: { x: 60, y: -15, z: -8 } },
        source: 'https://pubchem.ncbi.nlm.nih.gov/compound/79025',
        link_label: '3D conformer',
        note: 'Alpha-D-glucopyranose, shown as PubChem CID 79025’s 3D conformer. Its six-membered pyranose ring has a chair-like pucker; atom centers and bonds come from the conformer. The listed 1 nm is a rough molecular envelope, not a bond length; ball radii are illustrative.' },
    'Human Hair': { id: 'hair-fiber', procedural: 'hair-fiber', geometry: 'mesh',
        presentation: { measure_axis: 'x', layout_width_factor: 1.1, focus_scale_factor: 2.1,
            display_extent_factor: 2 },
        basis_url: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4663634/',
        basis_label: 'Hair cuticle structure: sub-micron X-ray and electron microscopy',
        note: 'An illustrative, cropped scalp-hair shaft, not a scan of one specimen. Its 100-micrometer width is calibrated to the dataset. Overlapping cuticle edges are spaced about 5-10 micrometers apart, with sub-micrometer relief consistent with approximately 0.5-micrometer cuticle cells. Slight ovality, brown pigment and a longitudinal keratin sheen are illustrative. Both cut ends are closed; no internal medulla is inferred.' },
    'Football Field': { id: 'regulation-football-field', procedural: 'regulation-football-field',
        geometry: 'mesh', presentation: { reference_size: 100, pitch: 34, yaw: -6,
            layout_width_factor: 1.4, focus_scale_factor: 1.45, display_extent_factor: 1.25 },
        basis_url: 'https://operations.nfl.com/the-rules/nfl-rulebook/',
        basis_label: 'NFL field dimensions and markings',
        note: 'A regulation NFL field of play: 100 yards (91.44 m) between the goal lines, with a 10-yard end zone at each end, so the whole turf is 120 yards long and 53⅓ yards wide. The listed size is the goal-line-to-goal-line span, marked by the white bracket. Five-yard lines, yard numbers, hash marks and the goalposts (crossbar 10 ft high, uprights 18½ ft apart) follow the NFL rulebook. Colors are generic, not a model of a particular stadium.' },
    'Solar System': { id: 'solar-system-today', procedural: 'solar-system', geometry: 'mesh',
        presentation: { reference_size: 1.2e13 / AU, pitch: 62, layout_width_factor: 1.2,
            focus_scale_factor: 0.72 },
        basis_url: 'https://ssd.jpl.nasa.gov/planets/approx_pos.html',
        basis_label: 'Orbits: JPL approximate planetary positions',
        note: 'The Sun, eight planets and Pluto at their positions for today, computed from JPL’s approximate orbital elements, with each orbit drawn to the same scale. Planet sizes are true to scale too, so tiny rings mark their positions. The main asteroid belt is shown as an illustrative population between about 2.1 and 3.3 au, rather than individual predicted asteroid positions. The listed 80 au is roughly the span of Pluto’s orbit (Neptune’s is 60 au).' }
};
// Procedural scenes by dimension. Other dimensions reuse a Length scene where its geometry
// matches their definition (see atomicVolumeMetadata).
export const proceduralModels = { length: proceduralLength, volume: {
    ...atomicVolumeMetadata,
    // 30 cubic angstroms is the space one molecule takes up in liquid water, so the molecule is
    // drawn at the equivalent-volume span V^(1/3) = 3.1 angstroms, the explorer's convention.
    // The scene's unit is the rms charge radius, so a sphere two units across holds (4/3) pi r^3.
    'Proton volume': { ...proceduralLength['Proton Radius'], id: 'proton-rms-charge-radius-volume', geometry: 'sphere',
        presentation: { reference_size: 2, layout_width_factor: 1.25, focus_scale_factor: 1.5, display_extent_factor: 1.25 },
        note: 'The proton charge-cloud illustration from the Length entry, as a sphere of the listed volume: the circle at the rms charge radius, 0.84075 femtometers, bounds a sphere of (4/3)\u03c0r\u00b3 = 2.5e-45 cubic meters. The proton has no hard surface, so the cloud continues past it; the volume is a convention built on one measured radius, not the space its quarks occupy.' },
    // The procedural cloud is drawn out to the same 100,000-au outer radius as the listed volume.
    'Oort Cloud volume': { ...proceduralLength['Oort Cloud'], id: 'oort-cloud-schematic-volume', geometry: 'sphere',
        note: 'The schematic Oort Cloud from the Length entry, as a sphere of the listed volume: a hypothetical outer radius of 100,000 au (NASA puts the outer edge somewhere between 10,000 and 100,000 au). The volume includes the inner cavity and is not the total volume of its comets; no one has observed the cloud directly.' },
    'Water molecule volume': { ...proceduralLength['Water Molecule'], id: 'nist-water-molecule-volume',
        note: 'The NIST gas-phase water molecule from the Length entry, drawn at the equivalent-volume span (V^(1/3) = 3.1 Å) of the listed 3.0e-29 cubic meters. That figure is the space each molecule takes up in liquid water at 20 °C: 18.015 grams per mole divided by the density, 998.2 kilograms per cubic meter, and Avogadro\'s number, so it includes the gaps between neighbors. A molecule has no hard surface, so its own volume depends on the boundary chosen.' }
}, area: {
    // In the Area explorer the slot is sqrt(A). A round object whose listed area is its
    // cross-section is drawn at diameter 2 sqrt(A / pi): measure_fraction sqrt(pi) / 2 of its
    // Length span. The proton scene's unit is the rms charge radius r, so sqrt(pi r^2) is sqrt(pi) units.
    'Proton cross-section': { ...proceduralLength['Proton Radius'], id: 'proton-rms-charge-radius-area',
        presentation: { reference_size: Math.sqrt(Math.PI), layout_width_factor: 1.25, focus_scale_factor: 1.5, display_extent_factor: 1.25 },
        note: 'The proton charge-cloud illustration from the Length entry. The circle at the rms charge radius, 0.84075 femtometers, encloses \u03c0r\u00b2 = 2.2e-30 square meters, the listed cross-section; the proton has no hard edge, and scattering probes the cloud inside and beyond it.' },
    'Hydrogen atom cross-section': { ...atomicModelMetadata['Hydrogen Atom'], id: 'hydrogen-1s-quantum-area',
        presentation: { ...atomicModelMetadata['Hydrogen Atom'].presentation, measure_fraction: Math.sqrt(Math.PI) / 2 },
        note: 'Hydrogen\u2019s 1s electron cloud from the Length entry. Its outlined circle at one Bohr radius (52.9 pm) encloses \u03c0a\u2080\u00b2 = 8.8e-21 square meters, the listed cross-section; the cloud thins out beyond it rather than ending.' },
    'Water molecule cross-section': { ...proceduralLength['Water Molecule'], id: 'nist-water-molecule-area',
        presentation: { ...proceduralLength['Water Molecule'].presentation, measure_fraction: Math.sqrt(Math.PI) / 2 },
        note: 'The NIST gas-phase water molecule from the Length entry, drawn so its representative 2.75 \u00c5 diameter bounds a disk of the listed 5.9e-20 square meters, the target a molecule presents in a collision. Atom centers and bond angle are measured; the disk is a convention.' },
} };


export function moleculeScene(data) {
    const scene = new THREE.Group();
    const colors = { C: 0x424950, O: 0xd8433e, H: 0xf7f9fc };
    const radii = { C: 0.29, O: 0.27, H: 0.18 };
    const sphere = new THREE.SphereGeometry(1, 20, 14);
    const rod = new THREE.CylinderGeometry(1, 1, 1, 10);
    const materials = Object.fromEntries(Object.entries(colors).map(([element, color]) =>
        [element, new THREE.MeshStandardMaterial({ color, roughness: 0.65, metalness: 0 })]));
    const rodMaterial = new THREE.MeshStandardMaterial({ color: 0x8a9198, roughness: 0.82 });
    const positions = data.atoms.map(atom => new THREE.Vector3(...atom.position));
    data.atoms.forEach((atom, index) => {
        const ball = new THREE.Mesh(sphere, materials[atom.element]);
        ball.position.copy(positions[index]);
        ball.scale.setScalar(radii[atom.element]);
        scene.add(ball);
    });
    for (const [a, b] of data.bonds) {
        const direction = positions[b].clone().sub(positions[a]);
        const bond = new THREE.Mesh(rod, rodMaterial);
        bond.position.copy(positions[a]).add(positions[b]).multiplyScalar(0.5);
        bond.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), direction.clone().normalize());
        bond.scale.set(0.065, direction.length(), 0.065);
        scene.add(bond);
    }
    return scene;
}

function seeded(seed) {
    return () => ((seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) + 0.5) / 4294967296;
}

// A hair shaft one unit across (x), cropped to 1.35 units tall. Cuticle scales
// overlap like roof tiles: each rises gently toward its free upper edge, then
// the surface steps back down to the next scale. Edges wander around the shaft.
function hairFiber() {
    const random = seeded(0x5eed1234);
    const radius = 0.5, length = 1.35, radial = 96, rows = 160;
    const step = 0.008, oval = 0.045;
    // Scale heights vary (about 5-10 micrometers on a 100 micrometer hair), and
    // each free edge meanders around the shaft with a jagged, torn look.
    const edges = [];
    for (let base = -0.12; base < length + 0.2; base += 0.055 + random() * 0.045)
        edges.push({ base, waves: [[1 + Math.floor(random() * 2), 0.018 + random() * 0.02],
            [2 + Math.floor(random() * 4), 0.006 + random() * 0.012],
            [7 + Math.floor(random() * 8), 0.002 + random() * 0.004],
            [23 + Math.floor(random() * 20), 0.0008 + random() * 0.0014]].map(([n, a]) => [n, a, random() * 2 * Math.PI]) });
    const bands = edges.length;
    // Per column, edge heights are forced upward so neighboring edges never cross.
    const edgeColumns = Array.from({ length: radial + 1 }, (_, column) => {
        const angle = 2 * Math.PI * column / radial;
        let previous = -Infinity;
        return edges.map(({ base, waves }) => (previous = Math.max(previous + 0.018,
            waves.reduce((y, [n, a, phase]) => y + a * Math.sin(n * angle + phase), base))));
    });
    const positions = [], colors = [], uvs = [], indices = [];
    const base = new THREE.Color(0x4b2e1e), shade = new THREE.Color();
    for (let row = 0; row <= rows; row++) {
        const s = length * row / rows;
        for (let column = 0; column <= radial; column++) {
            const angle = 2 * Math.PI * column / radial;
            const heights = edgeColumns[column];
            let band = 0;
            while (band < bands - 2 && heights[band + 1] <= s) band++;
            const t = THREE.MathUtils.clamp((s - heights[band]) / (heights[band + 1] - heights[band]), 0, 1);
            // Flat plate with a raised lip at its free (upper) edge, then a step down.
            const lip = t > 0.88 ? (t - 0.88) / 0.12 : 0;
            const r = radius * (1 + step * (0.25 + 0.55 * t + 0.35 * lip * lip) + 0.0012 * Math.sin(angle * 41 + s * 7));
            positions.push(r * (1 + oval) * Math.cos(angle), s - length / 2, r * (1 - oval) * Math.sin(angle));
            // The overlapping edge shades the lower part of the next scale.
            shade.copy(base).multiplyScalar(0.94 + 0.06 * Math.pow(t, 0.45));
            colors.push(shade.r, shade.g, shade.b);
            uvs.push(column / radial, row / rows);
        }
    }
    for (let row = 0; row < rows; row++)
        for (let column = 0; column < radial; column++) {
            const a = row * (radial + 1) + column, b = a + radial + 1;
            indices.push(a, b, a + 1, a + 1, b, b + 1);
        }
    const geometry = new THREE.BufferGeometry();
    geometry.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
    geometry.setAttribute('color', new THREE.Float32BufferAttribute(colors, 3));
    geometry.setAttribute('uv', new THREE.Float32BufferAttribute(uvs, 2));
    geometry.setIndex(indices);
    geometry.computeVertexNormals();
    const cuticle = new THREE.MeshPhysicalMaterial({ vertexColors: true, roughness: 0.36,
        metalness: 0, anisotropy: 0.55, anisotropyRotation: Math.PI / 2 });
    cuticle.userData.environment = 0.55; // keratin has a soft sheen
    const scene = new THREE.Group();
    scene.add(new THREE.Mesh(geometry, cuticle));
    // Exact end rings close the shaft without gaps or coplanar disk overlays.
    for (const endRow of [0, rows]) {
        const sign = endRow === 0 ? -1 : 1;
        const capPositions = [0, sign * length / 2, 0], capColors = [0.16, 0.075, 0.03], capIndices = [];
        for (let column = 0; column < radial; column++) {
            const start = 3 * (endRow * (radial + 1) + column);
            capPositions.push(...positions.slice(start, start + 3));
            capColors.push(0.31, 0.17, 0.085);
            const current = column + 1, next = (column + 1) % radial + 1;
            capIndices.push(...(sign > 0 ? [0, next, current] : [0, current, next]));
        }
        const capGeometry = new THREE.BufferGeometry();
        capGeometry.setAttribute('position', new THREE.Float32BufferAttribute(capPositions, 3));
        capGeometry.setAttribute('color', new THREE.Float32BufferAttribute(capColors, 3));
        capGeometry.setIndex(capIndices);
        capGeometry.computeVertexNormals();
        const cap = new THREE.Mesh(capGeometry,
            new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.78 }));
        cap.name = sign > 0 ? 'hair-top-cut' : 'hair-bottom-cut';
        scene.add(cap);
    }
    return scene;
}

function arrow(from, to, radius, material) {
    const direction = to.clone().sub(from), length = direction.length();
    const group = new THREE.Group();
    if (length < 1e-6) return group;
    const head = Math.min(length * 0.45, radius * 7);
    const shaft = new THREE.Mesh(new THREE.CylinderGeometry(radius, radius, length - head, 8), material);
    shaft.position.y = (length - head) / 2;
    const cone = new THREE.Mesh(new THREE.ConeGeometry(radius * 2.6, head, 12), material);
    cone.position.y = length - head / 2;
    group.add(shaft, cone);
    group.position.copy(from);
    group.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), direction.normalize());
    return group;
}

// Two wavelengths along +X (one model unit is one wavelength): electric field
// in Y (red), magnetic field in Z (blue), with field-vector arrows, an axis
// triad at the origin, the travel direction, and a one-wavelength bracket.
function lightWave() {
    const scene = new THREE.Group();
    const cycles = 2, amplitude = 0.3, samples = 200, start = -cycles / 2;
    const curve = axis => new THREE.CatmullRomCurve3(Array.from({ length: samples + 1 }, (_, index) => {
        const x = cycles * index / samples, wave = amplitude * Math.sin(2 * Math.PI * x);
        return new THREE.Vector3(start + x, axis === 'y' ? wave : 0, axis === 'z' ? wave : 0);
    }));
    const electric = new THREE.MeshStandardMaterial({ color: 0xe0443a, emissive: 0x7a1510, emissiveIntensity: 0.5, roughness: 0.5 });
    const magnetic = new THREE.MeshStandardMaterial({ color: 0x3a7be0, emissive: 0x10307a, emissiveIntensity: 0.5, roughness: 0.5 });
    const neutral = new THREE.MeshStandardMaterial({ color: 0x59636e, roughness: 0.7 });
    scene.add(new THREE.Mesh(new THREE.TubeGeometry(curve('y'), 400, 0.012, 10), electric));
    scene.add(new THREE.Mesh(new THREE.TubeGeometry(curve('z'), 400, 0.012, 10), magnetic));
    const fieldArrows = (axis, material) => {
        const faded = material.clone();
        faded.transparent = true;
        faded.opacity = 0.55;
        for (let index = 1; index < cycles * 16; index++) {
            const x = index / 16, value = amplitude * Math.sin(2 * Math.PI * x);
            if (Math.abs(value) < 0.05) continue;
            const tip = new THREE.Vector3(start + x, axis === 'y' ? value : 0, axis === 'z' ? value : 0);
            scene.add(arrow(new THREE.Vector3(start + x, 0, 0), tip, 0.0035, faded));
        }
    };
    fieldArrows('y', electric);
    fieldArrows('z', magnetic);
    // Propagation axis, extending past the wave to an arrowhead.
    const end = start + cycles + 0.18;
    scene.add(arrow(new THREE.Vector3(start - 0.04, 0, 0), new THREE.Vector3(end, 0, 0), 0.006, neutral));
    // Axis triad at the origin: E up, B toward the viewer.
    scene.add(arrow(new THREE.Vector3(start - 0.04, 0, 0), new THREE.Vector3(start - 0.04, amplitude + 0.12, 0), 0.006, electric));
    scene.add(arrow(new THREE.Vector3(start - 0.04, 0, 0), new THREE.Vector3(start - 0.04, 0, amplitude + 0.12), 0.006, magnetic));
    scene.add(anchor('E', new THREE.Vector3(start - 0.04, amplitude + 0.2, 0), 'is-electric'));
    scene.add(anchor('B', new THREE.Vector3(start - 0.04, 0, amplitude + 0.2), 'is-magnetic'));
    scene.add(anchor('Direction of travel', new THREE.Vector3(end - 0.05, -0.1, 0)));
    scene.add(anchor('Electric field', new THREE.Vector3(start + 1.25, amplitude + 0.07, 0), 'is-electric'));
    scene.add(anchor('Magnetic field', new THREE.Vector3(start + 0.75, -0.07, amplitude + 0.05), 'is-magnetic'));
    // One wavelength, crest to crest, above the first two electric crests.
    const bracketY = amplitude + 0.2, from = start + 0.25, to = start + 1.25, ink = 0x2f3a45;
    scene.add(screenLine('x', to - from, new THREE.Vector3((from + to) / 2, bracketY, 0), ink));
    for (const x of [from, to])
        scene.add(screenLine('y', 0.14, new THREE.Vector3(x, bracketY - 0.05, 0), ink));
    scene.add(anchor('Wavelength λ = 500 nm', new THREE.Vector3((from + to) / 2, bracketY + 0.1, 0)));
    return scene;
}

// Hydrogen 1s: radius r (Bohr radii) follows Gamma(k=3, rate=2); dots stop at
// the 95% sphere. A line marks the Bohr radius, which is the listed value.
function hydrogen1s() {
    const scene = new THREE.Group();
    const random = seeded(0x1234abcd);
    const positions = [];
    while (positions.length < 3 * 9000) {
        const radius = -Math.log(random() * random() * random()) / 2;
        if (radius > HYDROGEN_95_RADIUS) continue;
        const z = 2 * random() - 1, angle = 2 * Math.PI * random();
        const circle = Math.sqrt(1 - z * z);
        positions.push(radius * circle * Math.cos(angle), radius * circle * Math.sin(angle), radius * z);
    }
    const geometry = new THREE.BufferGeometry();
    geometry.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
    const cloud = new THREE.Points(geometry, new THREE.PointsMaterial({
        color: 0x2675ae, size: 1.6, sizeAttenuation: false, transparent: true, opacity: 0.3, depthWrite: false }));
    cloud.userData.pointSize = { max: 1.7, perPixel: 1 / 45 };
    const boundary = new THREE.Mesh(new THREE.SphereGeometry(HYDROGEN_95_RADIUS, 48, 32),
        new THREE.MeshBasicMaterial({ color: 0x2675ae, transparent: true, opacity: 0.05, depthWrite: false }));
    const ink = 0x2f3a45;
    scene.add(boundary, cloud, screenLine('x', 1, new THREE.Vector3(0.5, 0, 0), ink),
        screenLine('y', 0.18, new THREE.Vector3(1, 0, 0), ink),
        anchor('Bohr radius (listed size)', new THREE.Vector3(0.5, 0.16, 0)),
        anchor('95% boundary', new THREE.Vector3(0, HYDROGEN_95_RADIUS + 0.12, 0)));
    return scene;
}

// JPL "Approximate Positions of the Planets", Table 1 (valid 1800-2050):
// a (au), e, I, L, long. perihelion, long. node (deg) at J2000 and per century.
const PLANETS = [
    ['Mercury', 2_439_700, 0x9a9590, [0.38709927, 0.20563593, 7.00497902, 252.25032350, 77.45779628, 48.33076593], [0.00000037, 0.00001906, -0.00594749, 149472.67411175, 0.16047689, -0.12534081]],
    ['Venus', 6_051_800, 0xe3c58f, [0.72333566, 0.00677672, 3.39467605, 181.97909950, 131.60246718, 76.67984255], [0.00000390, -0.00004107, -0.00078890, 58517.81538729, 0.00268329, -0.27769418]],
    ['Earth', 6_371_000, 0x4a7fc1, [1.00000261, 0.01671123, -0.00001531, 100.46457166, 102.93768193, 0], [0.00000562, -0.00004392, -0.01294668, 35999.37244981, 0.32327364, 0]],
    ['Mars', 3_389_500, 0xc1603a, [1.52371034, 0.09339410, 1.84969142, -4.55343205, -23.94362959, 49.55953891], [0.00001847, 0.00007882, -0.00813131, 19140.30268499, 0.44441088, -0.29257343]],
    ['Jupiter', 69_911_000, 0xd2b48c, [5.20288700, 0.04838624, 1.30439695, 34.39644051, 14.72847983, 100.47390909], [-0.00011607, -0.00013253, -0.00183714, 3034.74612775, 0.21252668, 0.20469106]],
    ['Saturn', 58_232_000, 0xe6d3a0, [9.53667594, 0.05386179, 2.48599187, 49.95424423, 92.59887831, 113.66242448], [-0.00125060, -0.00050991, 0.00193609, 1222.49362201, -0.41897216, -0.28867794]],
    ['Uranus', 25_362_000, 0x9fd8e0, [19.18916464, 0.04725744, 0.77263783, 313.23810451, 170.95427630, 74.01692503], [-0.00196176, -0.00004397, -0.00242939, 428.48202785, 0.40805281, 0.04240589]],
    ['Neptune', 24_622_000, 0x4b70dd, [30.06992276, 0.00859048, 1.77004347, -55.12002969, 44.96476227, 131.78422574], [0.00026291, 0.00005105, 0.00035372, 218.45945325, -0.32241464, -0.00508664]],
    ['Pluto', 1_188_300, 0xc9b8a4, [39.48211675, 0.24882730, 17.14001206, 238.92903833, 224.06891629, 110.30393684], [-0.00031596, 0.00005170, 0.00004818, 145.20780515, -0.04062942, -0.01183482]]
];
const radians = THREE.MathUtils.degToRad;
function orbitalElements(elements, rates, centuries) {
    const [a, e, inclination, meanLongitude, perihelion, node] = elements.map((value, index) => value + rates[index] * centuries);
    return { a, e, inclination: radians(inclination), node: radians(node),
        argument: radians(perihelion - node), meanAnomaly: radians(meanLongitude - perihelion) };
}
// Heliocentric ecliptic (J2000) coordinates in au for an eccentric anomaly.
function orbitPoint({ a, e, inclination, node, argument }, eccentricAnomaly) {
    const x = a * (Math.cos(eccentricAnomaly) - e), y = a * Math.sqrt(1 - e * e) * Math.sin(eccentricAnomaly);
    const cw = Math.cos(argument), sw = Math.sin(argument), cn = Math.cos(node), sn = Math.sin(node);
    const ci = Math.cos(inclination), si = Math.sin(inclination);
    return [(cw * cn - sw * sn * ci) * x + (-sw * cn - cw * sn * ci) * y,
        (cw * sn + sw * cn * ci) * x + (-sw * sn + cw * cn * ci) * y,
        sw * si * x + cw * si * y];
}
export function planetPositions(date = new Date()) {
    const centuries = (date.getTime() / 86_400_000 + 2_440_587.5 - 2_451_545) / 36_525;
    return PLANETS.map(([name, , , elements, rates]) => {
        const orbit = orbitalElements(elements, rates, centuries);
        const M = Math.atan2(Math.sin(orbit.meanAnomaly), Math.cos(orbit.meanAnomaly));
        let E = M + orbit.e * Math.sin(M);
        for (let step = 0; step < 12; step++) E -= (E - orbit.e * Math.sin(E) - M) / (1 - orbit.e * Math.cos(E));
        return { name, position: orbitPoint(orbit, E) };
    });
}

// Ecliptic x/y map to scene X/-Z so the orbital plane is horizontal; the
// registry pitch tilts it toward the viewer. One scene unit is one au.
// When planet labels would overlap, the earlier name here wins (the Sun first).
const LABEL_PRIORITY = ['Earth', 'Jupiter', 'Saturn', 'Neptune', 'Uranus', 'Mars', 'Venus', 'Mercury', 'Pluto'];
function solarSystem(date = new Date()) {
    const scene = new THREE.Group();
    const centuries = (date.getTime() / 86_400_000 + 2_440_587.5 - 2_451_545) / 36_525;
    const toScene = ([x, y, z]) => new THREE.Vector3(x, z, -y);
    const sphere = new THREE.SphereGeometry(1, 24, 16);
    const sun = new THREE.Mesh(sphere, new THREE.MeshBasicMaterial({ color: 0xffd36b }));
    sun.scale.setScalar(695_700_000 / AU);
    Object.assign(sun.userData, { outline: true, sphere: true, label: 'Sun', labelLayout: 'orbit',
        labelPriority: 0, markerRadius: 1.8, markerPadding: 0.6 });
    scene.add(sun);
    const positions = new Map(planetPositions(date).map(({ name, position }) => [name, position]));
    for (const [name, radius, color, elements, rates] of PLANETS) {
        const orbit = orbitalElements(elements, rates, centuries);
        const points = Array.from({ length: 721 }, (_, index) => toScene(orbitPoint(orbit, 2 * Math.PI * index / 720)));
        const line = new THREE.Line(new THREE.BufferGeometry().setFromPoints(points),
            new THREE.LineBasicMaterial({ color: 0xffffff, transparent: true, opacity: name === 'Pluto' ? 0.16 : 0.3 }));
        const planet = new THREE.Mesh(sphere, new THREE.MeshStandardMaterial({ color, roughness: 0.8 }));
        planet.position.copy(toScene(positions.get(name)));
        planet.scale.setScalar(radius / AU);
        planet.name = name;
        Object.assign(planet.userData, { outline: true, sphere: true, label: name, labelLayout: 'orbit',
            labelPriority: LABEL_PRIORITY.indexOf(name) + 1, markerRadius: 1.5, markerPadding: 0.5 });
        scene.add(line, planet);
    }
    const random = seeded(0x4a57e);
    const belt = [];
    for (let index = 0; index < 1200; index++) {
        const angle = random() * 2 * Math.PI, radius = Math.sqrt(2.1 ** 2 + random() * (3.3 ** 2 - 2.1 ** 2));
        belt.push(radius * Math.cos(angle), (random() - 0.5) * 0.22, radius * Math.sin(angle));
    }
    const beltGeometry = new THREE.BufferGeometry();
    beltGeometry.setAttribute('position', new THREE.Float32BufferAttribute(belt, 3));
    const asteroids = new THREE.Points(beltGeometry, new THREE.PointsMaterial({ color: 0xcbbca4,
        size: 0.75, sizeAttenuation: false, transparent: true, opacity: 0.35, depthWrite: false }));
    asteroids.name = 'Main asteroid belt';
    asteroids.userData.pointSize = { max: 1.2, perPixel: 1 / 900 };
    scene.add(asteroids);
    const beltLabel = anchor('Asteroid belt', new THREE.Vector3(-2.8, 0, 0));
    Object.assign(beltLabel.userData, { labelLayout: 'orbit', labelPriority: LABEL_PRIORITY.length + 1 });
    scene.add(beltLabel);
    return scene;
}

export function proceduralScene(kind, entry) {
    if (atomicScenes[kind]) return atomicScenes[kind](entry);
    if (cosmicScenes[kind]) return cosmicScenes[kind](entry);
    if (nearbySpaceScenes[kind]) return nearbySpaceScenes[kind](entry);
    if (outerSolarScenes[kind]) return outerSolarScenes[kind](entry);
    if (particleScaleScenes[kind]) return particleScaleScenes[kind](entry);
    if (organelleScenes[kind]) return organelleScenes[kind](entry);
    if (waveScenes[kind]) return waveScenes[kind](entry);
    if (kind === 'hair-fiber') return hairFiber();
    if (kind === 'regulation-football-field') return footballFieldRenderScene();
    if (kind === 'solar-system') return solarSystem();
    return new THREE.Group();
}
