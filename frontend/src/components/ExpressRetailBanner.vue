<template>
  <div class="express-banner">
    <svg
      viewBox="0 0 430 74"
      class="express-logo-svg"
      role="img"
      aria-label="Express Retail PRO"
    >
      <!-- Speed lines & Cart -->
      <g transform="translate(18, 12)">
        <line x1="0" y1="10" x2="15" y2="10" stroke="#93c5fd" stroke-width="2.2" stroke-linecap="round" />
        <line x1="4" y1="17" x2="18" y2="17" stroke="#93c5fd" stroke-width="2" stroke-linecap="round" />
        <line x1="8" y1="24" x2="19" y2="24" stroke="#93c5fd" stroke-width="1.8" stroke-linecap="round" />
        <path
          d="M15 8h7l6 24h24l5-16H24"
          fill="none"
          stroke="#e2e8f0"
          stroke-width="2.4"
          stroke-linecap="round"
          stroke-linejoin="round"
        />
        <line x1="27" y1="21" x2="53" y2="21" stroke="#cbd5e1" stroke-width="1.4" />
        <line x1="29" y1="26" x2="51" y2="26" stroke="#cbd5e1" stroke-width="1.4" />
        <line x1="34" y1="16" x2="35" y2="32" stroke="#cbd5e1" stroke-width="1.4" />
        <line x1="43" y1="16" x2="43" y2="32" stroke="#cbd5e1" stroke-width="1.4" />
        <circle cx="31" cy="39" r="3" fill="#ffffff" />
        <circle cx="48" cy="39" r="3" fill="#ffffff" />
        <!-- Orange Swoosh -->
        <path
          d="M12 43c16 9 37 6 50-5"
          fill="none"
          stroke="#f97316"
          stroke-width="4"
          stroke-linecap="round"
        />
        <path
          d="M21 5c8-4 19-3 26 2"
          fill="none"
          stroke="#ef4444"
          stroke-width="3"
          stroke-linecap="round"
        />
      </g>

      <!-- Brand Typography -->
      <text
        x="96"
        y="46"
        font-family="Segoe UI, Arial, sans-serif"
        font-size="33"
        font-weight="800"
        font-style="italic">
        <tspan fill="#ef4444">Ex</tspan>
        <tspan fill="#ffffff">press Retail</tspan>
      </text>
      <text
        x="342"
        y="61"
        font-family="Segoe UI, Arial, sans-serif"
        font-size="13"
        font-weight="700"
        font-style="italic"
        fill="#ef4444"
        letter-spacing="1.2"
      >
        PRO
      </text>
    </svg>
  </div>
</template>

<style scoped>
.express-banner {
  background: linear-gradient(180deg, #1b3a7a 0%, #173068 100%);
  border-radius: 6px;
  max-width: 440px;
  margin: 0 auto 14px;
  padding: 6px 18px;
  box-shadow: 0 3px 8px rgba(23, 48, 104, 0.2);
  display: flex;
  justify-content: center;
}

.express-logo-svg {
  width: 100%;
  max-width: 390px;
  height: auto;
  display: block;
}
</style>
