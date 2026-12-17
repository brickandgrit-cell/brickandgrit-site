// Brick Atlas — animated 3D subway scene (Three.js, self-hosted)
import * as THREE from './vendor/three.module.min.js';

const box = document.getElementById('train3d');
if (box) {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.shadowMap.enabled = true;
  box.querySelector('.stage').appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0x0c0c0c);
  scene.fog = new THREE.Fog(0x0c0c0c, 28, 75);
  const camera = new THREE.PerspectiveCamera(38, 2, 0.1, 200);

  // lights: night platform
  scene.add(new THREE.HemisphereLight(0x8899ff, 0x221a14, 0.55));
  const key = new THREE.DirectionalLight(0xffffff, 1.4);
  key.position.set(8, 14, 10); key.castShadow = true;
  key.shadow.mapSize.set(1024, 1024); key.shadow.camera.left = -30; key.shadow.camera.right = 30;
  scene.add(key);
  const lamps = [];
  for (let i = -3; i <= 3; i++) {
    const l = new THREE.PointLight(0xffd9a0, 18, 14, 2); l.position.set(i * 9, 6, -4.5); scene.add(l); lamps.push(l);
    const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.12, 12, 12), new THREE.MeshBasicMaterial({ color: 0xffe2b3 }));
    bulb.position.copy(l.position); scene.add(bulb);
  }

  // ground, tracks, platform
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(200, 60), new THREE.MeshStandardMaterial({ color: 0x1a1816, roughness: 1 }));
  ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; scene.add(ground);
  const railMat = new THREE.MeshStandardMaterial({ color: 0x9a9a9a, metalness: 0.9, roughness: 0.3 });
  for (const z of [-0.75, 0.75]) { const r = new THREE.Mesh(new THREE.BoxGeometry(200, 0.12, 0.1), railMat); r.position.set(0, 0.26, z); scene.add(r); }
  const sleeperGeo = new THREE.BoxGeometry(0.35, 0.18, 2.4), sleeperMat = new THREE.MeshStandardMaterial({ color: 0x2d241c, roughness: 1 });
  for (let x = -100; x < 100; x += 1.1) { const s = new THREE.Mesh(sleeperGeo, sleeperMat); s.position.set(x, 0.1, 0); s.receiveShadow = true; scene.add(s); }
  const platform = new THREE.Mesh(new THREE.BoxGeometry(70, 1.1, 5), new THREE.MeshStandardMaterial({ color: 0x3b3a37, roughness: 0.9 }));
  platform.position.set(0, 0.55, -4.6); platform.receiveShadow = true; scene.add(platform);
  const edge = new THREE.Mesh(new THREE.BoxGeometry(70, 0.05, 0.35), new THREE.MeshBasicMaterial({ color: 0xf2c230 }));
  edge.position.set(0, 1.12, -2.3); scene.add(edge);

  // station sign
  const signTex = (() => {
    const c = document.createElement('canvas'); c.width = 1024; c.height = 160; const g = c.getContext('2d');
    g.fillStyle = '#111'; g.fillRect(0, 0, 1024, 160); g.fillStyle = '#fff'; g.font = 'bold 60px Helvetica, Arial, sans-serif';
    g.textBaseline = 'middle'; g.fillText('149 St–Grand Concourse', 40, 84);
    [['2', '#EE352E', 880], ['5', '#00933C', 960]].forEach(([n, col, x]) => { g.fillStyle = col; g.beginPath(); g.arc(x, 80, 46, 0, 7); g.fill(); g.fillStyle = '#fff'; g.font = 'bold 64px Helvetica'; g.textAlign = 'center'; g.fillText(n, x, 84); g.textAlign = 'left'; });
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
  })();
  const sign = new THREE.Mesh(new THREE.PlaneGeometry(9, 1.4), new THREE.MeshBasicMaterial({ map: signTex }));
  const back = new THREE.Mesh(new THREE.PlaneGeometry(70, 9), new THREE.MeshStandardMaterial({ color: 0x24221f, roughness: 1 }));
  back.position.set(0, 4.5, -7.2); scene.add(back);
  sign.position.set(6, 5.4, -7.15); scene.add(sign);

  // graffiti texture for the cars — bold whole-car pieces
  const PIECES = [
    ['BRICK', ['#ff3b1f', '#f2c230'], '#1f6feb'],
    ['&GRIT', ['#00c2d1', '#1f6feb'], '#ff5fa2'],
    ['BRONX', ['#f2c230', '#ff8a00'], '#16267a'],
    ['1977', ['#ff5fa2', '#7a1e2b'], '#00c2d1'],
    ['STYLE', ['#2f7d4f', '#b7f34a'], '#ff3b1f'],
    ['WARS', ['#ff3b1f', '#ffd400'], '#111'],
  ];
  function carTexture(i) {
    const c = document.createElement('canvas'); c.width = 2048; c.height = 512; const g = c.getContext('2d');
    // steel base with panel lines
    const steel = g.createLinearGradient(0, 0, 0, 512); steel.addColorStop(0, '#c9ccd0'); steel.addColorStop(.5, '#9ea3a8'); steel.addColorStop(1, '#7d8186');
    g.fillStyle = steel; g.fillRect(0, 0, 2048, 512);
    g.strokeStyle = 'rgba(0,0,0,.18)'; for (let x = 0; x < 2048; x += 64) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, 512); g.stroke(); }
    const [word, fill, back] = PIECES[i % PIECES.length];
    // background blast
    g.save(); g.globalAlpha = .9; g.fillStyle = back;
    g.beginPath(); g.moveTo(80, 470);
    for (let x = 80; x <= 1960; x += 70) g.quadraticCurveTo(x + 35, 380 + Math.sin(x * .02 + i) * 60, x + 70, 460);
    g.lineTo(1960, 140); for (let x = 1960; x >= 80; x -= 90) g.quadraticCurveTo(x - 45, 60 + Math.cos(x * .03 + i) * 50, x - 90, 130); g.closePath(); g.fill(); g.restore();
    // letters
    g.font = '900 300px "Arial Black", Impact, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.save(); g.translate(1024, 290); g.rotate(-.04 + (i % 2) * .06); g.scale(1.15, 1);
    g.lineJoin = 'round'; g.lineWidth = 46; g.strokeStyle = '#111'; g.strokeText(word, 10, 12);
    g.lineWidth = 26; g.strokeStyle = '#fff'; g.strokeText(word, 0, 0);
    const lg = g.createLinearGradient(0, -150, 0, 150); lg.addColorStop(0, fill[0]); lg.addColorStop(1, fill[1]); g.fillStyle = lg; g.fillText(word, 0, 0);
    g.globalAlpha = .55; g.fillStyle = '#fff'; g.fillRect(-700, -130, 1400, 26); g.restore();
    // stars and drips
    g.fillStyle = '#fff'; for (let k = 0; k < 14; k++) { const x = 120 + Math.random() * 1800, y = 60 + Math.random() * 380; g.beginPath(); for (let a = 0; a < 10; a++) { const r = a % 2 ? 7 : 18; g.lineTo(x + Math.cos(a * Math.PI / 5) * r, y + Math.sin(a * Math.PI / 5) * r); } g.fill(); }
    // window band
    g.fillStyle = '#121418'; for (let w = 0; w < 8; w++) g.fillRect(110 + w * 240, 70, 150, 110);
    g.fillStyle = 'rgba(255,230,170,.35)'; for (let w = 0; w < 8; w++) g.fillRect(118 + w * 240, 78, 134, 94);
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
  }

  const train = new THREE.Group(); scene.add(train);
  const CAR = 10.5, CARS = 5;
  const wheelGeo = new THREE.CylinderGeometry(0.42, 0.42, 0.25, 20), wheelMat = new THREE.MeshStandardMaterial({ color: 0x222, metalness: .8, roughness: .4 });
  const wheels = [];
  for (let i = 0; i < CARS; i++) {
    const tex = carTexture(i);
    const side = new THREE.MeshStandardMaterial({ map: tex, metalness: .35, roughness: .45 });
    const plain = new THREE.MeshStandardMaterial({ color: 0xa7abb0, metalness: .7, roughness: .35 });
    const roof = new THREE.MeshStandardMaterial({ color: 0x6d7176, metalness: .6, roughness: .5 });
    const body = new THREE.Mesh(new THREE.BoxGeometry(CAR - .4, 2.9, 2.6), [plain, plain, roof, plain, side, side]);
    body.position.set(i * CAR, 2.05, 0); body.castShadow = true; train.add(body);
    for (const dx of [-3.6, -2.8, 2.8, 3.6]) for (const z of [-.95, .95]) {
      const w = new THREE.Mesh(wheelGeo, wheelMat); w.rotation.x = Math.PI / 2; w.position.set(i * CAR + dx, .55, z); train.add(w); wheels.push(w);
    }
  }
  // headlights on the first car
  for (const z of [-.7, .7]) {
    const hl = new THREE.Mesh(new THREE.CircleGeometry(.16, 16), new THREE.MeshBasicMaterial({ color: 0xfff3c4 }));
    hl.position.set((CARS - 1) * CAR + CAR / 2 - .19, 1.3, z); hl.rotation.y = Math.PI / 2; train.add(hl);
  }
  const span = CAR * CARS;

  // camera rig with drag to orbit
  let yaw = -.55, pitch = .2, targetYaw = yaw, targetPitch = pitch, dragging = false, px = 0, py = 0;
  const el = renderer.domElement;
  el.addEventListener('pointerdown', e => { dragging = true; px = e.clientX; py = e.clientY; el.setPointerCapture(e.pointerId); });
  el.addEventListener('pointermove', e => { if (!dragging) return; targetYaw -= (e.clientX - px) * .005; targetPitch = Math.max(.02, Math.min(.7, targetPitch + (e.clientY - py) * .003)); px = e.clientX; py = e.clientY; });
  el.addEventListener('pointerup', () => dragging = false);

  let speed = 1, running = true;
  const btn = box.querySelector('.t3d-toggle');
  if (btn) btn.addEventListener('click', () => { running = !running; btn.textContent = running ? 'Stop the train' : 'Start the train'; });

  function resize() { const w = box.clientWidth, h = Math.max(320, Math.min(620, w * .5)); renderer.setSize(w, h); camera.aspect = w / h; camera.updateProjectionMatrix(); }
  new ResizeObserver(resize).observe(box); resize();

  let x = -span / 2, last = performance.now(), t0 = last;
  function frame(now) {
    const dt = Math.min(.05, (now - last) / 1000); last = now;
    const target = running && !reduce ? 1 : 0; speed += (target - speed) * dt * 1.5;
    x += speed * dt * 9; if (x > 30) x = -span - 10;
    train.position.x = x;
    wheels.forEach(w => w.rotation.y += speed * dt * 21);
    if (!dragging) targetYaw += reduce ? 0 : dt * .03;
    yaw += (targetYaw - yaw) * .06; pitch += (targetPitch - pitch) * .06;
    const R = 21; camera.position.set(Math.sin(yaw) * R, 2.5 + Math.sin(pitch) * R * .55, Math.cos(yaw) * R);
    camera.lookAt(0, 2.4, 0);
    lamps.forEach((l, i) => l.intensity = 16 + Math.sin(now * .003 + i) * 1.5);
    renderer.render(scene, camera);
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
}
