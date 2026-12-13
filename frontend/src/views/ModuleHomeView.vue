<script setup>
import { computed } from "vue";
import { useRoute } from "vue-router";
import { getNavGroup } from "@/data/navigation";
import { getModule, iconImages, tilePalette } from "@/data/modules";

const route = useRoute();

const moduleId = computed(() => route.meta.moduleId);
const moduleData = computed(() => getModule(moduleId.value));
const navGroup = computed(() => getNavGroup(moduleId.value));
const items = computed(() => navGroup.value?.items ?? []);

function tileStyle(index) {
  return tilePalette[index % tilePalette.length];
}

function imageFor(icon) {
  return iconImages[icon] || iconImages.dashboard;
}
</script>

<template>
  <div v-if="moduleData" class="space-y-4">
    <div class="overflow-hidden rounded-2xl border shadow-sm" :class="moduleData.headerCls">
      <div class="h-1 w-full bg-gradient-to-r" :class="moduleData.accent"></div>
      <div class="flex items-center justify-between gap-3 p-4 sm:p-5">
        <div class="flex items-center gap-3">
          <span class="flex h-14 w-14 items-center justify-center rounded-2xl bg-white/80 ring-4 shadow-inner" :class="moduleData.ring">
            <img :src="moduleData.image" :alt="moduleData.title" class="h-10 w-10 object-contain drop-shadow-md" />
          </span>
          <div>
            <h1 class="text-xl sm:text-2xl font-extrabold tracking-tight text-slate-900">{{ moduleData.title }}</h1>
            <p class="mt-0.5 text-[12px] font-semibold text-slate-500">{{ items.length }} menu available</p>
          </div>
        </div>
        <RouterLink
          to="/"
          class="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 bg-white/80 px-3 py-1.5 text-[12px] font-bold text-slate-700 shadow-sm transition-colors hover:bg-white"
        >
          <svg class="h-4 w-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M15 18l-6-6 6-6"/></svg>
          Dashboard
        </RouterLink>
      </div>
    </div>

    <div class="rounded-2xl border border-slate-200 bg-white/70 p-2.5 shadow-sm">
      <div class="grid grid-cols-3 gap-2 sm:grid-cols-4 md:grid-cols-6">
        <RouterLink
          v-for="(item, i) in items"
          :key="item.to"
          :to="item.to"
          class="group flex flex-col items-center justify-center gap-1.5 rounded-xl border px-2 py-4 text-center transition-all duration-150 hover:-translate-y-0.5 hover:shadow-md"
          :class="[tileStyle(i).bg, tileStyle(i).border, tileStyle(i).hover]"
        >
          <div class="flex h-12 w-12 items-center justify-center">
            <img :src="imageFor(item.icon)" :alt="item.label" class="h-12 w-12 object-contain drop-shadow-sm transition-transform duration-150 group-hover:scale-110" loading="lazy" />
          </div>
          <p class="text-[11px] font-extrabold leading-tight" :class="tileStyle(i).title">{{ item.label }}</p>
        </RouterLink>
      </div>
    </div>
  </div>
</template>
