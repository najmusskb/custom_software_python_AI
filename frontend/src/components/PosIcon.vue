<script setup>
defineProps({
  name: {
    type: String,
    required: true,
  },
  size: {
    type: [Number, String],
    default: 18,
  },
  color: {
    type: String,
    default: "currentColor",
  },
});
</script>

<template>
  <svg
    :width="size"
    :height="size"
    viewBox="0 0 24 24"
    fill="none"
    xmlns="http://www.w3.org/2000/svg"
    aria-hidden="true"
  >
    <template v-if="name === 'dashboard'">
      <rect x="3" y="3" width="7.5" height="7.5" rx="2" :stroke="color" stroke-width="1.9" />
      <rect x="13.5" y="3" width="7.5" height="7.5" rx="2" :stroke="color" stroke-width="1.9" />
      <rect x="3" y="13.5" width="7.5" height="7.5" rx="2" :stroke="color" stroke-width="1.9" />
      <rect x="13.5" y="13.5" width="7.5" height="7.5" rx="2" :stroke="color" stroke-width="1.9" />
    </template>

    <template v-else-if="name === 'sales'">
      <path
        d="M12 3v18M16.5 7.5c0-1.9-2-3-4.5-3s-4.5 1.1-4.5 3c0 2.1 2.2 2.8 4.5 3.3 2.3.5 4.5 1.2 4.5 3.4 0 2-2 3.3-4.5 3.3s-4.5-1.2-4.5-3.2"
        :stroke="color"
        stroke-width="2"
        stroke-linecap="round"
      />
    </template>

    <template v-else-if="name === 'purchase'">
      <path
        d="M3 4.5h2.5l2 10h10.5l2-7H6.2"
        :stroke="color"
        stroke-width="1.9"
        stroke-linecap="round"
        stroke-linejoin="round"
      />
      <circle cx="9.2" cy="18.5" r="1.4" :fill="color" />
      <circle cx="17" cy="18.5" r="1.4" :fill="color" />
    </template>

    <template v-else-if="name === 'package'">
      <path
        d="M12 3l8 4.5v9L12 21l-8-4.5v-9L12 3Z"
        :stroke="color"
        stroke-width="1.9"
        stroke-linejoin="round"
      />
      <path d="M12 12l8-4.5M12 12v9M12 12L4 7.5" :stroke="color" stroke-width="1.8" stroke-linejoin="round" />
    </template>

    <template v-else-if="name === 'accounts'">
      <rect x="4" y="4" width="16" height="16" rx="2.5" :stroke="color" stroke-width="1.9" />
      <path d="M8 9h8M8 13h5M8 16.5h3" :stroke="color" stroke-width="1.9" stroke-linecap="round" />
    </template>

    <template v-else-if="name === 'hr'">
      <circle cx="9" cy="8.5" r="3" :stroke="color" stroke-width="1.9" />
      <path d="M3.5 19c0-2.8 2.4-4.5 5.5-4.5s5.5 1.7 5.5 4.5" :stroke="color" stroke-width="1.9" stroke-linecap="round" />
      <circle cx="16.5" cy="9.5" r="2.2" :stroke="color" stroke-width="1.8" />
      <path d="M17.5 14.8c1.9.4 3.2 1.7 3.2 3.7" :stroke="color" stroke-width="1.8" stroke-linecap="round" />
    </template>

    <template v-else-if="name === 'reports'">
      <path d="M4 19.5h16" :stroke="color" stroke-width="1.9" stroke-linecap="round" />
      <rect x="5.5" y="11" width="3" height="6" rx="0.8" :stroke="color" stroke-width="1.8" />
      <rect x="10.5" y="6" width="3" height="11" rx="0.8" :stroke="color" stroke-width="1.8" />
      <rect x="15.5" y="8.5" width="3" height="8.5" rx="0.8" :stroke="color" stroke-width="1.8" />
    </template>

    <template v-else-if="name === 'administration'">
      <circle cx="12" cy="12" r="3" :stroke="color" stroke-width="1.9" />
      <path
        d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09a1.65 1.65 0 0 0-1-1.51 1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09a1.65 1.65 0 0 0 1.51-1 1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33h.08a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82v.08a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1Z"
        :stroke="color"
        stroke-width="1.6"
      />
    </template>

    <template v-else-if="name === 'monitor'">
      <path d="M3 12h4l2.5-6 4 12 2.5-6H21" :stroke="color" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
    </template>

    <template v-else-if="name === 'billing'">
      <rect x="2.5" y="5.5" width="19" height="13" rx="2.5" :stroke="color" stroke-width="1.9" />
      <path d="M2.5 10h19" :stroke="color" stroke-width="1.9" />
      <path d="M6.5 14.5h4" :stroke="color" stroke-width="1.9" stroke-linecap="round" />
    </template>

    <template v-else-if="name === 'search'">
      <circle cx="11" cy="11" r="6.5" :stroke="color" stroke-width="1.9" />
      <path d="M16 16l4.2 4.2" :stroke="color" stroke-width="1.9" stroke-linecap="round" />
    </template>

    <template v-else-if="name === 'bell'">
      <path
        d="M18 8.5a6 6 0 1 0-12 0c0 5-2 6.5-2 6.5h16s-2-1.5-2-6.5Z"
        :stroke="color"
        stroke-width="1.9"
        stroke-linejoin="round"
      />
      <path d="M10.3 18.5a1.8 1.8 0 0 0 3.4 0" :stroke="color" stroke-width="1.9" stroke-linecap="round" />
    </template>

    <template v-else-if="name === 'plus'">
      <path d="M12 5v14M5 12h14" :stroke="color" stroke-width="2.2" stroke-linecap="round" />
    </template>

    <template v-else-if="name === 'menu'">
      <path d="M4 7h16M4 12h16M4 17h16" :stroke="color" stroke-width="2" stroke-linecap="round" />
    </template>

    <template v-else-if="name === 'chevron-down'">
      <path d="M6 9l6 6 6-6" :stroke="color" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
    </template>

    <template v-else-if="name === 'chevrons-left'">
      <path d="M13 7l-5 5 5 5M18 7l-5 5 5 5" :stroke="color" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
    </template>

    <template v-else-if="name === 'chevrons-right'">
      <path d="M6 7l5 5-5 5M11 7l5 5-5 5" :stroke="color" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
    </template>

    <template v-else-if="name === 'arrow-up-right'">
      <path d="M7 17L17 7M9 7h8v8" :stroke="color" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
    </template>

    <template v-else-if="name === 'alert'">
      <path
        d="M12 3.5L2.5 19.5h19L12 3.5Z"
        :stroke="color"
        stroke-width="1.9"
        stroke-linejoin="round"
      />
      <path d="M12 9.5v4.5" :stroke="color" stroke-width="2" stroke-linecap="round" />
      <circle cx="12" cy="16.8" r="1" :fill="color" />
    </template>
  </svg>
</template>
