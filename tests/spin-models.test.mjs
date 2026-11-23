import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import * as THREE from '../js/vendor/three/three.module.min.js';
import { angularEntry } from '../js/experiences/angular-models.js';
import { createAngularRig } from '../js/experiences/angular-rig.js';
import '../js/experiences/motion-math.js';

const read = path => fs.readFileSync(new URL(`../${path}`, import.meta.url));
const { models } = JSON.parse(read('content/visualizations/models.json'));
const { items } = JSON.parse(read('exports/json/dimensions/angular-velocity.json'));
const dimension = 'angular-velocity';

// Resolve the same loader imports that index.html supplies through its import map.
const moduleURL = source => `data:text/javascript;base64,${Buffer.from(source).toString('base64')}`;
const three = new URL('../js/vendor/three/three.module.min.js', import.meta.url);
const utils = moduleURL(read('js/vendor/three/addons/utils/BufferGeometryUtils.js').toString()
    .replace("from 'three'", `from '${three}'`));
const { GLTFLoader } = await import(moduleURL(read('js/vendor/three/addons/loaders/GLTFLoader.js').toString()
    .replace("from 'three'", `from '${three}'`)
    .replace("from '../utils/BufferGeometryUtils.js'", `from '${utils}'`)));
const loader = new GLTFLoader();
const tau = 2 * Math.PI;
const sizeOf = object => new THREE.Box3().setFromObject(object, true).getSize(new THREE.Vector3());
const named = (root, name) => root.getObjectByName(THREE.PropertyBinding.sanitizeNodeName(name));
function near(actual, expected, tolerance = 1e-6) {
    assert.ok(Math.abs(actual - expected) <= tolerance, `${actual} != ${expected}`);
}

const cases = [
    ['London Eye', tau / 1800, [0, 0, 1], 16, -1, '120 m outer rim', 'x', 120],
    ['Car wheel at 60 mph', 60 * 1609.344 / 3600 / .32, [0, 0, 1], 19, -1, '205-60R16 tire envelope', 'x', .6524],
    ['Hard drive platter at 5400 rpm', 5400 * tau / 60, [0, 1, 0], 24, -1, 'Single 65 mm platter', 'x', 65],
    ['Hard drive platter at 7200 rpm', 7200 * tau / 60, [0, 1, 0], 24, -1, 'Single 65 mm platter', 'x', 65],
    ['Ultracentrifuge rotor', 100000 * tau / 60, [0, 1, 0], 51, -1, 'Tube1', null, 51],
    ['Dentist drill turbine', 400000 * tau / 60, [0, 0, 1], 53, -1, '10 mm sectioned head', 'x', 10],
    ['Pulsar', 173.68794799450 * tau, [0, 1, 0], 180 - 2.39993 * 180 / Math.PI, 1, 'Star', 'x', 22.72],
    ['Fastest known pulsar', 716.35556 * tau, [0, 1, 0], 45, 1, 'Star', 'x', 32],
];

for (const [name, omega, localAxis, tilt, sense, geometryName, axis, calibration] of cases) {
    test(`${name} uses the catalog rate, authored spindle, and dimensioned geometry`, async () => {
        const item = items.find(item => item.name === name);
        const entry = angularEntry(item, models);
        assert.match(entry.id, /^spin-/);
        near(item.value, omega, 1e-10);
        const spec = entry.angular_motion;
        assert.deepEqual(spec.rotations[0], { node: 'Rotor', axis: localAxis, ratio: sense });
        near(spec.view_tilt, tilt);
        near(entry.presentation.reference_size, calibration);
        const bytes = read(entry.src);
        const { scene } = await loader.parseAsync(bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.byteLength), '');
        const shape = named(scene, geometryName);
        assert.ok(shape, geometryName);
        if (axis) near(sizeOf(shape)[axis], name === 'Fastest known pulsar' ? 24 : calibration, 1e-4);
        if (name === 'Fastest known pulsar') {
            const limit = named(scene, 'Conditional 16 km nonrotating-radius bound');
            near(sizeOf(limit).x, 32.18, 1e-4); // Radius 16, plus the width of the reference line.
        }
        if (name === 'Ultracentrifuge rotor') {
            const vertices = shape.geometry.getAttribute('position');
            const direction = new THREE.Vector3().fromBufferAttribute(vertices, 1)
                .sub(new THREE.Vector3().fromBufferAttribute(vertices, 0));
            near(direction.length(), calibration, 1e-4);
            near(direction.angleTo(new THREE.Vector3(0, -1, 0)), Math.PI / 6);
            assert.equal(scene.getObjectByName('Rotor').children.filter(node => /^Tube/.test(node.name)).length, 6);
        }
        if (name.startsWith('Hard drive')) {
            const chassis = sizeOf(scene.getObjectByName('Housing'));
            near(chassis.x, 69.85, 1e-4);
            near(chassis.z, 100.35, 1e-4);
            near(chassis.y, name.includes('5400') ? 7 : 6.8, 1e-4);
        }
        if (name === 'Dentist drill turbine') {
            const shank = sizeOf(named(scene, 'ISO 1797 shank'));
            near(shank.x, 1.6);
            near(sizeOf(scene).z, 21.1, 1e-4);
        }

        const root = new THREE.Group();
        root.add(scene);
        const radians = THREE.MathUtils.degToRad;
        root.rotation.set(...['pitch', 'yaw', 'roll'].map(key => radians(entry.presentation[key] || 0)));
        const rig = createAngularRig(root, spec);
        rig.faceCamera(spec.view_side, spec.view_tilt, spec.view_roll);
        const rotor = rig.rotations[0];
        assert.equal(rotor.ratio, sense, 'presentation preserves the authored sense');
        const axisToCamera = rotor.axis.clone().transformDirection(rotor.node.matrixWorld);
        near(axisToCamera.z, -sense * Math.cos(radians(tilt)));
        const housing = scene.getObjectByName('Housing');
        const fixed = housing.matrixWorld.clone();
        const capsule = scene.getObjectByName('Capsule01');
        const cabinRest = capsule?.getWorldQuaternion(new THREE.Quaternion());

        const rate = 10 ** ScaleMotionMath.timeBounds(dimension, item.value).fit;
        const state = ScaleMotionMath.cycleState(dimension, item.value, rate, rate, spec.repetitions);
        assert.equal(state.unresolved, false);
        near(state.visibleHz, .25);
        rig.setPhase(state.phase);
        root.updateMatrixWorld(true);
        const quarterTurn = new THREE.Quaternion().setFromAxisAngle(rotor.axis, sense * Math.PI / 2);
        near(rotor.node.quaternion.angleTo(rotor.rest.clone().multiply(quarterTurn)), 0);
        assert.ok(housing.matrixWorld.equals(fixed));
        if (capsule) {
            assert.equal(rig.rotations.length, 33);
            near(capsule.getWorldQuaternion(new THREE.Quaternion()).angleTo(cabinRest), 0);
        }
        // A rate that would represent sixteen physical turns per display second is frozen.
        const tooFast = ScaleMotionMath.cycleState(dimension, item.value, rate, 16 * tau / omega, spec.repetitions);
        assert.equal(tooFast.unresolved, true);
        assert.equal(tooFast.phase, 0);
    });
}
