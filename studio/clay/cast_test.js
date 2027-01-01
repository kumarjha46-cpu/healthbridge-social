// shows a cast side by side: node clay/render.js clay/cast_test.js en still 0,1,2 540
import * as E from './engine.js'; import {Elephant, Fox, Mouse, Owl, Snail} from './cast_fable.js';
let A; export function setup() { E.world.background = E.sky('#8fd0f0', '#ffe3b8'); E.add(E.world, new E.THREE.CircleGeometry(30, 60), '#cfe08a', 0, 0, 0, 1, 1, 1, -E.PI/2); A = {el: new Elephant(E.world), fox: new Fox(E.world), mo: new Mouse(E.world), owl: new Owl(E.world), sn: new Snail(E.world)}; }
export function frame(t) { const {el, fox, mo, owl, sn} = A, m = .5+.5*E.sin(t*9);
  const k = Math.floor(t); [el, fox, mo, owl].forEach((a, i) => a.g.visible = false); const x = 0;
  if (k === 0) { el.pose({x: -1.3, ry: .35, mouth: m}, t); fox.pose({x: 1.1, ry: -.3, mouth: m, R: [.9, 1.9, .5]}, t); mo.pose({x: .1, z: 1.6, mouth: m}, t); E.shot(0, 1.9, 9.5, 0, 1.6, 0, 32); }
  if (k === 1) { fox.pose({mouth: m, R: [.8, 2.0, .5], L: [-.8, 1.9, .4]}, t); E.shot(.6, 1.9, 4.9, 0, 1.65, 0, 32); }
  if (k === 2) { el.pose({mouth: m, flap: 1}, t); E.shot(.8, 2.2, 6.6, 0, 1.8, 0, 32); }
  if (k === 3) { mo.pose({mouth: m, R: [.4, 1.2, .3], bro: [-.6, 1]}, t); E.shot(.3, 1.0, 2.9, 0, .85, 0, 32); }
  if (k === 4) { owl.pose({mouth: m, R: [.9, 1.5, .4]}, t); E.shot(.4, 1.6, 5.4, 0, 1.3, 0, 32); }
  sn.pose({x: 1, z: 2, ry: -.4}, t); E.gl.render(E.world, E.cam); E.grade(); }
