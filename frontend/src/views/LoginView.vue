<script setup>
import { computed, onMounted, ref } from "vue";
import { useRoute, useRouter } from "vue-router";
import { login } from "@/services/api";
import { useAppStore } from "@/stores/app";
import { useAuthStore } from "@/stores/auth";

const router = useRouter();
const route = useRoute();
const appStore = useAppStore();
const auth = useAuthStore();
const REMEMBER_KEY = "pos_login_username";

const root = ref(null);
const username = ref("");
const password = ref("");
const showPass = ref(false);
const remember = ref(false);
const loading = ref(false);
const error = ref("");
const shake = ref(false);
const focused = ref("");
const mouse = ref({ x: 0, y: 0 });
const eye = ref({ x: 0, y: 0 });
const cardTilt = ref({ x: 0, y: 0 });
const sparks = Array.from({ length: 12 }, (_, i) => i + 1);

const eyeStyle = computed(() => ({ transform: `translate(${eye.value.x}px, ${eye.value.y}px)` }));
const cursorStyle = computed(() => ({ left: `${mouse.value.x}px`, top: `${mouse.value.y}px` }));
const cardStyle = computed(() => ({
  transform: `perspective(1200px) rotateX(${cardTilt.value.x}deg) rotateY(${cardTilt.value.y}deg)`,
}));
const sceneStyle = computed(() => ({
  transform: `rotateX(${cardTilt.value.x * 0.7}deg) rotateY(${cardTilt.value.y * 0.7}deg)`,
}));
const usernameActive = computed(() => focused.value === "username" || !!username.value);
const passwordActive = computed(() => focused.value === "password" || !!password.value);
const ready = computed(() => !!username.value.trim() && !!password.value);
const robotClass = computed(() => ({
  "robot-busy": loading.value,
  "robot-alert": !!error.value,
  "robot-happy": ready.value && !error.value && !loading.value,
}));
const sceneClass = computed(() => ({
  "scene-error": !!error.value,
  "scene-loading": loading.value,
  "scene-ready": ready.value && !error.value && !loading.value,
}));

function sparkStyle(i) {
  return {
    left: `${(i * 37 + 11) % 96}%`,
    top: `${(i * 53 + 7) % 92}%`,
    animationDelay: `${i * 0.45}s`,
    animationDuration: `${4 + (i % 5)}s`,
  };
}

function onMove(e) {
  const el = root.value;
  if (!el) return;
  const r = el.getBoundingClientRect();
  const x = e.clientX - r.left;
  const y = e.clientY - r.top;
  mouse.value = { x, y };
  const nx = Math.max(-1, Math.min(1, x / r.width - 0.5));
  const ny = Math.max(-1, Math.min(1, y / r.height - 0.5));
  eye.value = { x: nx * 7, y: ny * 5 };
  cardTilt.value = { x: -ny * 3.5, y: nx * 4 };
}

function onLeave() {
  mouse.value = { x: 0, y: 0 };
  eye.value = { x: 0, y: 0 };
  cardTilt.value = { x: 0, y: 0 };
}

function triggerShake() {
  shake.value = false;
  requestAnimationFrame(() => {
    shake.value = true;
    setTimeout(() => (shake.value = false), 500);
  });
}

async function submit() {
  error.value = "";
  if (!username.value.trim() || !password.value) {
    error.value = "Username and password required.";
    triggerShake();
    return;
  }
  loading.value = true;
  try {
    const res = await login({ username: username.value.trim(), password: password.value });
    if (remember.value) localStorage.setItem(REMEMBER_KEY, username.value.trim());
    else localStorage.removeItem(REMEMBER_KEY);
    auth.setUser(res.user);
    const redirect = typeof route.query.redirect === "string" && route.query.redirect ? route.query.redirect : "/";
    router.replace(redirect);
  } catch (e) {
    error.value = e?.response?.data?.detail || "Login failed. Try again.";
    triggerShake();
  } finally {
    loading.value = false;
  }
}

onMounted(() => {
  const saved = localStorage.getItem(REMEMBER_KEY);
  if (saved) {
    username.value = saved;
    remember.value = true;
  }
  appStore.initTheme();
  appStore.loadBranding();
});
</script>

<template>
  <div ref="root" class="login-root relative h-screen w-full overflow-hidden bg-[#050816] text-white flex items-center justify-center px-3 py-3" @mousemove="onMove" @mouseleave="onLeave">
    <div class="scene pointer-events-none absolute inset-0" :class="sceneClass" :style="sceneStyle">
      <div class="floor"></div>
      <div class="cube cube-a"><i v-for="n in 6" :key="n"></i></div>
      <div class="cube cube-b"><i v-for="n in 6" :key="n"></i></div>
      <div class="ring ring-a"></div>
      <div class="ring ring-b"></div>
      <div class="plane plane-a"></div>
      <div class="plane plane-b"></div>
      <div class="orb orb-a"></div>
      <div class="orb orb-b"></div>
      <span v-for="i in sparks" :key="i" class="spark" :style="sparkStyle(i)"></span>
      <div class="cursor-glow" :style="cursorStyle"></div>
    </div>

    <div class="relative z-10 w-full max-w-[840px] grid grid-cols-1 sm:grid-cols-2 gap-3 sm:gap-6 items-center justify-center">
      <div class="flex flex-col items-center">
        <div class="robot-stage relative w-[118px] sm:w-full sm:max-w-[360px] lg:max-w-[390px]" :class="robotClass">
          <div class="robot-aura absolute left-1/2 top-1/2 h-52 w-52 -translate-x-1/2 -translate-y-1/2 rounded-full sm:h-72 sm:w-72 lg:h-80 lg:w-80"></div>
          <svg class="login-robot relative h-auto w-full" viewBox="0 0 160 160" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
            <defs>
              <linearGradient id="loginHead" x1="42" y1="34" x2="118" y2="96" gradientUnits="userSpaceOnUse">
                <stop stop-color="#f8fbff" />
                <stop offset="0.45" stop-color="#dbeafe" />
                <stop offset="1" stop-color="#93c5fd" />
              </linearGradient>
              <linearGradient id="loginHeadStroke" x1="34" y1="32" x2="126" y2="100" gradientUnits="userSpaceOnUse">
                <stop stop-color="#ffffff" stop-opacity="0.95" />
                <stop offset="1" stop-color="#6366f1" stop-opacity="0.55" />
              </linearGradient>
              <radialGradient id="loginFace" cx="0.5" cy="0.35" r="0.75">
                <stop stop-color="#1e293b" />
                <stop offset="1" stop-color="#020617" />
              </radialGradient>
              <radialGradient id="loginEyeGrad" cx="0.4" cy="0.3" r="0.8">
                <stop stop-color="#a5f3fc" />
                <stop offset="0.45" stop-color="#22d3ee" />
                <stop offset="1" stop-color="#2563eb" />
              </radialGradient>
              <linearGradient id="loginBody" x1="54" y1="104" x2="106" y2="144" gradientUnits="userSpaceOnUse">
                <stop stop-color="#22d3ee" />
                <stop offset="0.5" stop-color="#6366f1" />
                <stop offset="1" stop-color="#a855f7" />
              </linearGradient>
              <linearGradient id="loginArm" x1="0" y1="108" x2="0" y2="138" gradientUnits="userSpaceOnUse">
                <stop stop-color="#a5b4fc" />
                <stop offset="1" stop-color="#4f46e5" />
              </linearGradient>
              <linearGradient id="loginEar" x1="0" y1="56" x2="0" y2="80" gradientUnits="userSpaceOnUse">
                <stop stop-color="#c4b5fd" />
                <stop offset="1" stop-color="#22d3ee" />
              </linearGradient>
              <radialGradient id="loginAntenna" cx="0.5" cy="0.5" r="0.5">
                <stop stop-color="#d1fae5" />
                <stop offset="0.45" stop-color="#34d399" />
                <stop offset="1" stop-color="#059669" />
              </radialGradient>
              <radialGradient id="loginCore" cx="0.5" cy="0.5" r="0.5">
                <stop stop-color="#ffffff" />
                <stop offset="0.4" stop-color="#67e8f9" />
                <stop offset="1" stop-color="#3b82f6" />
              </radialGradient>
              <radialGradient id="loginBotGlow" cx="0.5" cy="0.5" r="0.5">
                <stop stop-color="#22d3ee" stop-opacity="0.45" />
                <stop offset="1" stop-color="#22d3ee" stop-opacity="0" />
              </radialGradient>
              <filter id="loginGlow" x="-50%" y="-50%" width="200%" height="200%">
                <feGaussianBlur stdDeviation="2.6" result="blur" />
                <feMerge><feMergeNode in="blur" /><feMergeNode in="SourceGraphic" /></feMerge>
              </filter>
            </defs>

            <circle cx="80" cy="82" r="72" fill="url(#loginBotGlow)" />
            <circle class="login-orbit" cx="80" cy="82" r="68" stroke="#67e8f9" stroke-opacity="0.22" stroke-width="1" stroke-dasharray="2 9" />
            <ellipse cx="80" cy="150" rx="42" ry="7" fill="#4f46e5" opacity="0.3" />

            <path d="M24 34l2.2 5.4 5.4 2.2-5.4 2.2L24 49.2l-2.2-5.4-5.4-2.2 5.4-2.2z" fill="#67e8f9" class="login-spark" />
            <path d="M137 58l1.8 4.4 4.4 1.8-4.4 1.8-1.8 4.4-1.8-4.4-4.4-1.8 4.4-1.8z" fill="#f0abfc" class="login-spark login-spark-2" />
            <path d="M126 126l1.5 3.7 3.7 1.5-3.7 1.5-1.5 3.7-1.5-3.7-3.7-1.5 3.7-1.5z" fill="#fcd34d" class="login-spark login-spark-3" />

            <line x1="80" y1="24" x2="80" y2="34" stroke="#a5b4fc" stroke-width="3.5" stroke-linecap="round" />
            <circle cx="80" cy="17" r="11" fill="#34d399" opacity="0.22" />
            <circle cx="80" cy="17" r="6.5" fill="url(#loginAntenna)" class="login-antenna" filter="url(#loginGlow)" />

            <rect x="27" y="55" width="11" height="25" rx="5.5" fill="url(#loginEar)" />
            <rect x="122" y="55" width="11" height="25" rx="5.5" fill="url(#loginEar)" />
            <rect x="30" y="59" width="4" height="17" rx="2" fill="#e0e7ff" opacity="0.55" />
            <rect x="126" y="59" width="4" height="17" rx="2" fill="#e0e7ff" opacity="0.55" />

            <rect x="34" y="32" width="92" height="68" rx="26" fill="url(#loginHead)" stroke="url(#loginHeadStroke)" stroke-width="1.5" />
            <path d="M52 39c8-5 18-7 28-7s20 2 28 7" stroke="#ffffff" stroke-opacity="0.65" stroke-width="2.5" stroke-linecap="round" />
            <ellipse cx="58" cy="47" rx="13" ry="5" fill="#ffffff" opacity="0.5" />
            <rect x="45" y="43" width="70" height="45" rx="17" fill="url(#loginFace)" stroke="#475569" stroke-opacity="0.75" stroke-width="1.2" />
            <path d="M52 49c6-4 14-6 24-6" stroke="#64748b" stroke-opacity="0.45" stroke-width="1.5" stroke-linecap="round" />

            <g class="login-brow" stroke="#67e8f9" stroke-opacity="0.55" stroke-width="1.8" stroke-linecap="round">
              <path d="M60 55q7-4 14 0" />
              <path d="M86 55q7-4 14 0" />
            </g>

            <g class="login-eye">
              <g :style="eyeStyle" filter="url(#loginGlow)">
                <ellipse cx="67" cy="64" rx="7" ry="6.5" fill="url(#loginEyeGrad)" />
                <ellipse cx="93" cy="64" rx="7" ry="6.5" fill="url(#loginEyeGrad)" />
                <circle cx="69.5" cy="61.5" r="2.2" fill="#ffffff" />
                <circle cx="95.5" cy="61.5" r="2.2" fill="#ffffff" />
              </g>
            </g>

            <ellipse cx="56" cy="76" rx="4.5" ry="2.8" fill="#f472b6" opacity="0.5" />
            <ellipse cx="104" cy="76" rx="4.5" ry="2.8" fill="#f472b6" opacity="0.5" />
            <path d="M70 74q10 8 20 0" stroke="#67e8f9" stroke-width="2.8" stroke-linecap="round" />
            <path d="M72 75.5q8 5.2 16 0" stroke="#ffffff" stroke-opacity="0.6" stroke-width="1" stroke-linecap="round" />

            <rect x="72" y="98" width="16" height="9" rx="4" fill="#818cf8" />
            <rect x="75" y="99" width="10" height="4" rx="2" fill="#c7d2fe" opacity="0.7" />

            <rect x="50" y="104" width="60" height="40" rx="15" fill="url(#loginBody)" />
            <ellipse cx="64" cy="111" rx="9" ry="4" fill="#ffffff" opacity="0.25" />
            <rect x="58" y="111" width="44" height="21" rx="8" fill="#0f172a" opacity="0.68" />
            <circle class="login-core" cx="80" cy="121.5" r="6.5" fill="url(#loginCore)" filter="url(#loginGlow)" />
            <circle cx="65" cy="136" r="2.4" fill="#22d3ee" class="login-chest" />
            <circle cx="80" cy="136" r="2.4" fill="#f472b6" class="login-chest" />
            <circle cx="95" cy="136" r="2.4" fill="#fbbf24" class="login-chest" />

            <rect x="39" y="108" width="11" height="28" rx="5.5" fill="url(#loginArm)" />
            <circle cx="44.5" cy="139" r="6" fill="#a5b4fc" />
            <circle cx="43" cy="137" r="2" fill="#ffffff" opacity="0.6" />

            <g class="login-wave">
              <rect x="110" y="108" width="11" height="28" rx="5.5" fill="url(#loginArm)" />
              <circle cx="115.5" cy="139" r="6" fill="#a5b4fc" />
              <circle cx="114" cy="137" r="2" fill="#ffffff" opacity="0.6" />
            </g>
          </svg>
          <div class="robot-shadow absolute bottom-0 left-1/2 h-2.5 w-40 -translate-x-1/2 rounded-full sm:h-3 sm:w-56 lg:w-64"></div>
        </div>
      </div>

      <div class="w-full max-w-[390px] mx-auto">
        <div class="glow-border rounded-2xl p-[1px] transition-transform duration-200" :class="shake ? 'shake' : ''" :style="cardStyle">
          <div class="rounded-2xl bg-[#0b1224]/90 backdrop-blur-xl p-5 sm:p-6 shadow-[0_16px_60px_rgba(0,0,0,0.55)]">
            <div class="flex items-center gap-2">
              <span class="h-1.5 w-1.5 rounded-full bg-cyan-300 shadow-[0_0_10px_#22d3ee]"></span>
              <p class="text-[11px] font-black uppercase tracking-[0.28em] text-slate-200">Najmus Sakib AI</p>
            </div>

            <form class="mt-5 space-y-3" @submit.prevent="submit">
              <div class="relative" :class="usernameActive ? 'input-active' : ''">
                <label for="login-username" class="sr-only">User Name</label>
                <span class="pointer-events-none absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400">
                  <svg class="h-4 w-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M20 21a8 8 0 0 0-16 0"/><circle cx="12" cy="8" r="4"/></svg>
                </span>
                <input id="login-username" v-model="username" type="text" autocomplete="username" autofocus placeholder="User Name"
                  class="h-11 w-full rounded-xl border border-white/10 bg-white/5 pl-10 pr-3 text-[12px] text-white placeholder:text-slate-400 outline-none transition-all focus:border-cyan-400/70 focus:bg-white/[0.08] focus:ring-2 focus:ring-cyan-400/20"
                  @focus="focused = 'username'" @blur="focused = ''" />
              </div>

              <div class="relative" :class="passwordActive ? 'input-active' : ''">
                <label for="login-password" class="sr-only">Password</label>
                <span class="pointer-events-none absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400">
                  <svg class="h-4 w-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 1 1 8 0v3"/></svg>
                </span>
                <input id="login-password" v-model="password" :type="showPass ? 'text' : 'password'" autocomplete="current-password" placeholder="Password"
                  class="h-11 w-full rounded-xl border border-white/10 bg-white/5 pl-10 pr-10 text-[12px] text-white placeholder:text-slate-400 outline-none transition-all focus:border-cyan-400/70 focus:bg-white/[0.08] focus:ring-2 focus:ring-cyan-400/20"
                  @focus="focused = 'password'" @blur="focused = ''" />
                <button type="button" @click="showPass = !showPass" class="absolute right-1.5 top-1/2 -translate-y-1/2 inline-flex h-8 w-8 items-center justify-center rounded-md text-slate-400 hover:bg-white/10 hover:text-white cursor-pointer" :aria-label="showPass ? 'Hide password' : 'Show password'">
                  <svg v-if="!showPass" class="h-3.5 w-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M2 12s3.5-6 10-6 10 6 10 6-3.5 6-10 6-10-6-10-6Z"/><circle cx="12" cy="12" r="2.7"/></svg>
                  <svg v-else class="h-3.5 w-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 3l18 18M10.6 10.7a2 2 0 1 0 2.8 2.8"/><path d="M9.5 5.1A11.4 11.4 0 0 1 12 5c6.5 0 10 7 10 7a16 16 0 0 1-3.8 4.4M6.2 6.3C2.8 8.2 2 12 2 12s3.5 7 10 7c1.8 0 3.4-.5 4.8-1.1"/></svg>
                </button>
              </div>

              <div class="flex items-center justify-between gap-2 pt-0.5">
                <label class="group inline-flex cursor-pointer select-none items-center gap-1.5 text-[10px] font-semibold text-slate-300">
                  <input v-model="remember" type="checkbox" class="peer sr-only" />
                  <span class="flex h-3.5 w-3.5 items-center justify-center rounded border border-white/20 bg-white/5 text-[#061021] transition-all peer-checked:border-cyan-300 peer-checked:bg-cyan-300 peer-focus-visible:ring-2 peer-focus-visible:ring-cyan-400/40">
                    <svg v-if="remember" class="h-2.5 w-2.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.5"><path d="M5 12l4 4L19 6"/></svg>
                  </span>
                  Remember username
                </label>
                <span class="text-[9px] text-slate-500">This device only</span>
              </div>

              <div v-if="error" aria-live="polite" class="flex items-start gap-2 rounded-xl border border-rose-400/30 bg-rose-500/10 px-3 py-2 text-[11px] font-semibold text-rose-200">
                <svg class="mt-0.5 h-3.5 w-3.5 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/></svg>
                <span>{{ error }}</span>
              </div>

              <button type="submit" :disabled="loading" :aria-busy="loading"
                class="group relative mt-1 inline-flex h-10 w-full items-center justify-center gap-2 overflow-hidden rounded-xl bg-gradient-to-r from-cyan-500 via-blue-600 to-fuchsia-600 px-4 text-[12px] font-extrabold text-white shadow-[0_8px_24px_rgba(37,99,235,0.45)] transition-all hover:brightness-110 hover:shadow-[0_12px_34px_rgba(34,211,238,0.35)] disabled:opacity-70 disabled:cursor-not-allowed cursor-pointer">
                <span class="absolute inset-0 -translate-x-full bg-gradient-to-r from-transparent via-white/25 to-transparent transition-transform duration-700 group-hover:translate-x-full"></span>
                <svg v-if="!loading" class="h-3.5 w-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M15 3h4a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-4"/><path d="M10 17l5-5-5-5"/><path d="M15 12H3"/></svg>
                <svg v-else class="h-3.5 w-3.5 animate-spin" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3a9 9 0 1 0 9 9" stroke-linecap="round"/></svg>
                {{ loading ? "Signing in..." : "Sign In" }}
              </button>

              <div v-if="loading" class="h-0.5 overflow-hidden rounded-full bg-white/10">
                <div class="login-progress h-full w-1/3 rounded-full bg-cyan-300"></div>
              </div>
            </form>

          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.login-root { perspective: 1000px; }
.scene { transform-style: preserve-3d; transition: transform 0.25s ease-out; }
.floor {
  position: absolute;
  left: -25%;
  right: -25%;
  bottom: -32%;
  height: 72%;
  background-image:
    linear-gradient(rgba(56, 189, 248, 0.16) 1px, transparent 1px),
    linear-gradient(90deg, rgba(56, 189, 248, 0.16) 1px, transparent 1px);
  background-size: 52px 52px;
  transform: rotateX(70deg) translateZ(-130px);
  transform-style: preserve-3d;
  animation: floorMove 7s linear infinite;
  -webkit-mask-image: linear-gradient(to top, #000 10%, transparent 85%);
  mask-image: linear-gradient(to top, #000 10%, transparent 85%);
  opacity: 0.5;
}
.cube { --half: 45px; position: absolute; width: 90px; height: 90px; transform-style: preserve-3d; }
.cube i { position: absolute; inset: 0; border: 1px solid rgba(34, 211, 238, 0.38); background: rgba(34, 211, 238, 0.035); box-shadow: inset 0 0 18px rgba(34, 211, 238, 0.12); }
.cube i:nth-child(1) { transform: translateZ(var(--half)); }
.cube i:nth-child(2) { transform: rotateY(180deg) translateZ(var(--half)); }
.cube i:nth-child(3) { transform: rotateY(90deg) translateZ(var(--half)); }
.cube i:nth-child(4) { transform: rotateY(-90deg) translateZ(var(--half)); }
.cube i:nth-child(5) { transform: rotateX(90deg) translateZ(var(--half)); }
.cube i:nth-child(6) { transform: rotateX(-90deg) translateZ(var(--half)); }
.cube-a { left: 12%; top: 16%; animation: cubeSpin 15s linear infinite; }
.cube-b { --half: 30px; right: 14%; bottom: 16%; width: 60px; height: 60px; animation: cubeSpin 10s linear infinite reverse; opacity: 0.75; }
.ring { position: absolute; width: 300px; height: 300px; border: 1px solid rgba(168, 85, 247, 0.25); border-radius: 50%; transform-style: preserve-3d; box-shadow: 0 0 40px rgba(168, 85, 247, 0.08); }
.ring-a { left: 50%; top: 50%; margin: -150px 0 0 -150px; animation: ringSpin 14s linear infinite; }
.ring-b { left: 50%; top: 50%; margin: -110px 0 0 -110px; width: 220px; height: 220px; border-color: rgba(34, 211, 238, 0.2); animation: ringSpinAlt 11s linear infinite; }
.plane { position: absolute; width: 180px; height: 110px; border-radius: 16px; border: 1px solid rgba(168, 85, 247, 0.18); background: linear-gradient(135deg, rgba(34, 211, 238, 0.06), rgba(168, 85, 247, 0.12)); backdrop-filter: blur(2px); transform-style: preserve-3d; }
.plane-a { left: 8%; bottom: 20%; animation: planeFloat 7s ease-in-out infinite; }
.plane-b { right: 8%; top: 20%; animation: planeFloatAlt 8s ease-in-out infinite; }
.orb { position: absolute; border-radius: 9999px; filter: blur(60px); opacity: 0.6; }
.orb-a { width: 360px; height: 360px; left: -90px; top: -80px; background: radial-gradient(circle at 30% 30%, #22d3ee, #2563eb 60%, transparent 70%); animation: floatA 9s ease-in-out infinite; }
.orb-b { width: 320px; height: 320px; right: -80px; bottom: -70px; background: radial-gradient(circle at 30% 30%, #e879f9, #7c3aed 60%, transparent 70%); animation: floatB 11s ease-in-out infinite; }
.spark { position: absolute; height: 3px; width: 3px; border-radius: 9999px; background: #67e8f9; box-shadow: 0 0 10px #22d3ee; opacity: 0.4; animation: sparkFloat 5s ease-in-out infinite; }
.cursor-glow { position: absolute; height: 260px; width: 260px; transform: translate(-50%, -50%); border-radius: 9999px; background: radial-gradient(circle, rgba(34, 211, 238, 0.12), transparent 65%); transition: left 0.18s ease-out, top 0.18s ease-out; }
.glow-border { background: linear-gradient(135deg, rgba(34, 211, 238, 0.8), rgba(59, 130, 246, 0.3), rgba(217, 70, 239, 0.8)); box-shadow: 0 0 34px rgba(34, 211, 238, 0.16), 0 0 70px rgba(168, 85, 247, 0.1); }
.input-active svg { color: #67e8f9; }
.robot-aura { background: radial-gradient(circle, rgba(34, 211, 238, 0.35), rgba(168, 85, 247, 0.2) 45%, transparent 70%); filter: blur(20px); animation: auraPulse 4s ease-in-out infinite; }
.robot-shadow { background: rgba(34, 211, 238, 0.35); filter: blur(8px); animation: auraPulse 3.4s ease-in-out infinite; }
.login-robot { animation: robotFloat 5s ease-in-out infinite; filter: drop-shadow(0 12px 22px rgba(2, 6, 23, 0.6)); }
.login-eye { transform-box: fill-box; transform-origin: center; animation: loginBlink 4.2s infinite; }
.login-antenna { transform-box: fill-box; transform-origin: center; animation: antennaPulse 2.2s ease-in-out infinite; }
.login-spark { transform-box: fill-box; transform-origin: center; animation: sparkle 3.4s ease-in-out infinite; }
.login-spark-2 { animation-delay: 0.8s; }
.login-spark-3 { animation-delay: 1.6s; }
.login-orbit { transform-box: view-box; transform-origin: 50% 51%; animation: orbitSpin 20s linear infinite; }
.login-brow { transform-box: fill-box; transform-origin: center; animation: browBob 4.5s ease-in-out infinite; }
.login-core { transform-box: fill-box; transform-origin: center; animation: corePulse 2.4s ease-in-out infinite; }
.login-wave { transform-origin: 115px 108px; animation: loginWave 3.6s ease-in-out infinite; }
.login-chest { animation: chestGlow 2.6s ease-in-out infinite; }
.login-progress { animation: progress 1.1s ease-in-out infinite; }
.shake { animation: shake 0.45s cubic-bezier(.36, .07, .19, .97) both; }
.scene-error .floor { background-image: linear-gradient(rgba(251, 113, 133, 0.18) 1px, transparent 1px), linear-gradient(90deg, rgba(251, 113, 133, 0.18) 1px, transparent 1px); }
.scene-error .cube i { border-color: rgba(251, 113, 133, 0.42); background: rgba(251, 113, 133, 0.04); }
.scene-error .orb-a { background: radial-gradient(circle at 30% 30%, #fb7185, #be123c 60%, transparent 70%); }
.scene-loading .cube-a { animation-duration: 6s; }
.scene-loading .ring-a { animation-duration: 6s; }
.scene-ready .orb-a { opacity: 0.78; }
.robot-busy .login-robot { animation: robotBusy 0.9s ease-in-out infinite; filter: drop-shadow(0 10px 22px rgba(251, 191, 36, 0.35)); }
.robot-alert .login-robot { animation: robotAlert 0.5s ease-in-out; filter: drop-shadow(0 10px 20px rgba(244, 63, 94, 0.45)); }
.robot-happy .login-robot { animation-duration: 3.2s; }
.robot-happy .login-chest { animation-duration: 1.1s; }

@keyframes floorMove { from { background-position: 0 0; } to { background-position: 0 52px; } }
@keyframes cubeSpin { from { transform: rotateX(-18deg) rotateY(0deg); } to { transform: rotateX(-18deg) rotateY(360deg); } }
@keyframes ringSpin { from { transform: rotateX(72deg) rotateZ(0deg); } to { transform: rotateX(72deg) rotateZ(360deg); } }
@keyframes ringSpinAlt { from { transform: rotateY(70deg) rotateZ(0deg); } to { transform: rotateY(70deg) rotateZ(-360deg); } }
@keyframes planeFloat { 0%, 100% { transform: translateY(0) rotateY(68deg) rotateX(12deg); } 50% { transform: translateY(-18px) rotateY(58deg) rotateX(18deg); } }
@keyframes planeFloatAlt { 0%, 100% { transform: translateY(0) rotateY(-68deg) rotateX(-12deg); } 50% { transform: translateY(16px) rotateY(-58deg) rotateX(-18deg); } }
@keyframes floatA { 0%, 100% { transform: translate(0, 0) scale(1); } 50% { transform: translate(35px, 25px) scale(1.08); } }
@keyframes floatB { 0%, 100% { transform: translate(0, 0) scale(1); } 50% { transform: translate(-28px, -32px) scale(1.06); } }
@keyframes sparkFloat { 0%, 100% { transform: translateY(0) scale(1); opacity: 0.25; } 50% { transform: translateY(-20px) scale(1.6); opacity: 0.75; } }
@keyframes shake { 10%, 90% { transform: translateX(-1px); } 20%, 80% { transform: translateX(2px); } 30%, 50%, 70% { transform: translateX(-4px); } 40%, 60% { transform: translateX(4px); } }
@keyframes robotFloat { 0%, 100% { transform: translateY(0) rotate(-1deg); } 50% { transform: translateY(-9px) rotate(1deg); } }
@keyframes robotBusy { 0%, 100% { transform: translateY(0) rotate(0deg); } 50% { transform: translateY(-5px) rotate(2deg); } }
@keyframes robotAlert { 0%, 100% { transform: rotate(0deg); } 25% { transform: rotate(-4deg); } 75% { transform: rotate(4deg); } }
@keyframes auraPulse { 0%, 100% { opacity: 0.5; transform: scale(0.95); } 50% { opacity: 0.9; transform: scale(1.08); } }
@keyframes loginBlink { 0%, 92%, 100% { transform: scaleY(1); } 95% { transform: scaleY(0.1); } 97% { transform: scaleY(1); } }
@keyframes antennaPulse { 0%, 100% { opacity: 0.7; transform: scale(0.9); } 50% { opacity: 1; transform: scale(1.25); } }
@keyframes sparkle { 0%, 100% { transform: scale(0.7) rotate(0deg); opacity: 0.5; } 50% { transform: scale(1.35) rotate(90deg); opacity: 1; } }
@keyframes orbitSpin { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
@keyframes browBob { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-1.5px); } }
@keyframes corePulse { 0%, 100% { opacity: 0.75; transform: scale(0.9); } 50% { opacity: 1; transform: scale(1.12); } }
@keyframes loginWave { 0%, 100% { transform: rotate(-135deg) rotate(0deg); } 50% { transform: rotate(-135deg) rotate(16deg); } }
@keyframes chestGlow { 0%, 100% { opacity: 0.45; } 50% { opacity: 1; } }
@keyframes progress { 0% { transform: translateX(-110%); } 100% { transform: translateX(320%); } }
</style>
