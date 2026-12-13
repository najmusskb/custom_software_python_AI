<script setup>
defineProps({
  type: {
    type: String,
    required: true,
  },
});
</script>

<template>
  <svg viewBox="0 0 220 130" class="card-art" aria-hidden="true">
    <!-- 1. Sales Entry -->
    <template v-if="type === 'sales-entry'">
      <defs>
        <linearGradient id="se-bg" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="#bae6fd" />
          <stop offset="100%" stop-color="#e0f2fe" />
        </linearGradient>
      </defs>
      <rect width="220" height="130" fill="url(#se-bg)" />
      <rect x="135" y="18" width="66" height="44" rx="4" fill="#7dd3fc" opacity="0.65" />
      <rect x="143" y="25" width="50" height="6" rx="2" fill="#ffffff" opacity="0.85" />
      <rect x="143" y="36" width="32" height="6" rx="2" fill="#ffffff" opacity="0.7" />
      <!-- Character -->
      <path d="M56 130c2-28 20-40 44-40s42 12 44 40H56Z" fill="#1e293b" />
      <path d="M88 90l12 22 12-22H88Z" fill="#93c5fd" />
      <path d="M97 94l3 16 3-16h-6Z" fill="#2563eb" />
      <ellipse cx="100" cy="60" rx="22" ry="25" fill="#fdba74" />
      <path d="M77 56c0-18 11-28 24-28 14 0 23 9 23 25-4-8-14-11-24-11-11 0-17 4-23 14Z" fill="#451a03" />
      <circle cx="91" cy="59" r="3.2" fill="#1e293b" />
      <circle cx="109" cy="59" r="3.2" fill="#1e293b" />
      <path d="M92 71c5 5 11 5 16 0" stroke="#9a3412" stroke-width="2.5" fill="none" stroke-linecap="round" />
      <!-- Pointing hand -->
      <path d="M138 98l26-16 8 8-22 22z" fill="#1e293b" />
      <circle cx="171" cy="83" r="8" fill="#fdba74" />
      <rect x="172" y="75" width="16" height="6" rx="3" fill="#fdba74" />
    </template>

    <!-- 2. Sales Record -->
    <template v-else-if="type === 'sales-record'">
      <defs>
        <linearGradient id="sr-bg" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="#93c5fd" />
          <stop offset="100%" stop-color="#dbeafe" />
        </linearGradient>
      </defs>
      <rect width="220" height="130" fill="url(#sr-bg)" />
      <rect x="16" y="16" width="54" height="58" rx="4" fill="#ffffff" opacity="0.55" />
      <rect x="24" y="25" width="38" height="4" rx="2" fill="#3b82f6" opacity="0.45" />
      <rect x="24" y="34" width="28" height="4" rx="2" fill="#3b82f6" opacity="0.45" />
      <!-- Clerk -->
      <path d="M70 112c2-22 18-32 38-32s36 10 38 32H70Z" fill="#1e3a8a" />
      <ellipse cx="108" cy="54" rx="19" ry="21" fill="#fed7aa" />
      <path d="M89 50c2-15 10-22 20-22 11 0 18 7 18 20-6-6-13-8-20-8-7 0-13 3-18 10Z" fill="#1e293b" />
      <circle cx="101" cy="53" r="2.6" fill="#0f172a" />
      <circle cx="115" cy="53" r="2.6" fill="#0f172a" />
      <path d="M102 64c4 3 8 3 12 0" stroke="#9a3412" stroke-width="2" fill="none" stroke-linecap="round" />
      <!-- Desk & Papers -->
      <rect x="0" y="95" width="220" height="35" fill="#e2e8f0" />
      <rect x="52" y="83" width="44" height="24" rx="2" fill="#ffffff" stroke="#94a3b8" />
      <line x1="58" y1="90" x2="88" y2="90" stroke="#64748b" stroke-width="2" />
      <line x1="58" y1="96" x2="80" y2="96" stroke="#94a3b8" stroke-width="2" />
      <rect x="132" y="70" width="42" height="28" rx="3" fill="#475569" />
      <rect x="136" y="74" width="34" height="20" rx="1" fill="#bfdbfe" />
    </template>

    <!-- 3. Customer Payment -->
    <template v-else-if="type === 'customer-payment'">
      <rect width="220" height="130" fill="#fef3c7" />
      <rect x="0" y="92" width="220" height="38" fill="#cbd5e1" />
      <!-- Cashier -->
      <path d="M62 104c4-22 20-32 42-32s38 10 42 32H62Z" fill="#ffffff" />
      <path d="M99 72l5 24 5-24h-10Z" fill="#ea580c" />
      <ellipse cx="104" cy="48" rx="20" ry="22" fill="#fdba74" />
      <path d="M84 44c2-14 10-20 20-20 12 0 19 6 20 18-6-5-13-7-21-7-7 0-13 3-19 9Z" fill="#7c2d12" />
      <rect x="89" y="42" width="13" height="9" rx="3" fill="none" stroke="#1e293b" stroke-width="2" />
      <rect x="106" y="42" width="13" height="9" rx="3" fill="none" stroke="#1e293b" stroke-width="2" />
      <line x1="102" y1="46" x2="106" y2="46" stroke="#1e293b" stroke-width="2" />
      <path d="M97 58c4 4 10 4 14 0" stroke="#9a3412" stroke-width="2.2" fill="none" stroke-linecap="round" />
      <!-- Thumbs up + Calculator -->
      <circle cx="52" cy="83" r="10" fill="#fdba74" />
      <rect x="49" y="67" width="6" height="12" rx="3" fill="#fdba74" />
      <rect x="150" y="66" width="38" height="36" rx="4" fill="#334155" />
      <rect x="155" y="71" width="28" height="9" rx="2" fill="#a7f3d0" />
      <circle cx="160" cy="88" r="2.5" fill="#94a3b8" />
      <circle cx="169" cy="88" r="2.5" fill="#94a3b8" />
      <circle cx="178" cy="88" r="2.5" fill="#f97316" />
    </template>

    <!-- 4. Supplier Payment -->
    <template v-else-if="type === 'supplier-payment'">
      <defs>
        <linearGradient id="sp-bg" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="#fb923c" />
          <stop offset="100%" stop-color="#f97316" />
        </linearGradient>
      </defs>
      <rect width="220" height="130" fill="url(#sp-bg)" />
      <!-- Hair & Head -->
      <path d="M74 44c-6-12 6-26 20-23 6-8 22-8 28 1 13-3 24 10 18 23z" fill="#7c2d12" />
      <ellipse cx="110" cy="60" rx="26" ry="29" fill="#fed7aa" />
      <!-- Big round glasses -->
      <circle cx="96" cy="55" r="11" fill="#ffffff" stroke="#1e293b" stroke-width="2.5" />
      <circle cx="124" cy="55" r="11" fill="#ffffff" stroke="#1e293b" stroke-width="2.5" />
      <line x1="107" y1="55" x2="113" y2="55" stroke="#1e293b" stroke-width="2.5" />
      <circle cx="96" cy="55" r="3" fill="#0f172a" />
      <circle cx="124" cy="55" r="3" fill="#0f172a" />
      <rect x="102" y="74" width="16" height="8" rx="4" fill="#ffffff" stroke="#7c2d12" stroke-width="1.5" />
      <!-- Shirt & Calculator -->
      <path d="M68 130c2-22 20-34 42-34s40 12 42 34H68Z" fill="#e2e8f0" />
      <rect x="86" y="92" width="48" height="32" rx="4" fill="#334155" />
      <rect x="92" y="97" width="36" height="8" rx="1" fill="#bae6fd" />
    </template>

    <!-- 5. Customer Due -->
    <template v-else-if="type === 'customer-due'">
      <rect width="220" height="130" fill="#134e4a" />
      <!-- Financial chart screen -->
      <rect x="14" y="14" width="76" height="52" rx="4" fill="#0f766e" stroke="#2dd4bf" stroke-width="1.5" />
      <rect x="24" y="42" width="8" height="16" fill="#5eead4" />
      <rect x="38" y="34" width="8" height="24" fill="#5eead4" />
      <rect x="52" y="26" width="8" height="32" fill="#99f6e4" />
      <rect x="66" y="38" width="8" height="20" fill="#5eead4" />
      <!-- Manager -->
      <path d="M88 118c2-24 18-36 38-36s36 12 38 36H88Z" fill="#0f172a" />
      <path d="M120 82l6 20 6-20h-12Z" fill="#14b8a6" />
      <ellipse cx="126" cy="55" rx="19" ry="22" fill="#fdba74" />
      <path d="M107 50c1-14 9-20 19-20 11 0 18 7 19 19-6-5-12-7-19-7-7 0-13 3-19 8Z" fill="#1e293b" />
      <rect x="112" y="50" width="11" height="7" rx="2" fill="none" stroke="#0f172a" stroke-width="1.8" />
      <rect x="128" y="50" width="11" height="7" rx="2" fill="none" stroke="#0f172a" stroke-width="1.8" />
      <rect x="0" y="98" width="220" height="32" fill="#1e293b" />
      <rect x="100" y="88" width="46" height="20" rx="2" fill="#f8fafc" />
    </template>

    <!-- 6. Expense Entry -->
    <template v-else-if="type === 'expense-entry'">
      <rect width="220" height="130" fill="#f8fafc" />
      <!-- Binders on left -->
      <rect x="18" y="58" width="14" height="46" rx="2" fill="#475569" />
      <rect x="34" y="54" width="14" height="50" rx="2" fill="#64748b" />
      <rect x="50" y="60" width="14" height="44" rx="2" fill="#334155" />
      <!-- Accountant -->
      <path d="M78 106c2-22 18-32 38-32s36 10 38 32H78Z" fill="#ffffff" stroke="#cbd5e1" />
      <path d="M112 74l4 20 4-20h-8Z" fill="#9a3412" />
      <ellipse cx="116" cy="48" rx="19" ry="21" fill="#fed7aa" />
      <path d="M97 44c2-14 10-20 19-20 10 0 17 6 19 18-6-5-12-7-19-7-7 0-13 3-19 9Z" fill="#92400e" />
      <circle cx="109" cy="48" r="2.5" fill="#1e293b" />
      <circle cx="123" cy="48" r="2.5" fill="#1e293b" />
      <path d="M110 58c4 3 8 3 12 0" stroke="#9a3412" stroke-width="2" fill="none" stroke-linecap="round" />
      <!-- Desk & Laptop -->
      <rect x="0" y="96" width="220" height="34" fill="#e2e8f0" />
      <path d="M138 72h42l-6 26h-42l6-26Z" fill="#334155" />
    </template>
  </svg>
</template>

<style scoped>
.card-art {
  width: 100%;
  height: 100%;
  display: block;
  object-fit: cover;
}
</style>
