<script setup>
import { computed } from "vue";
import { useRoute } from "vue-router";
import { useAppStore } from "@/stores/app";
import PosIcon from "@/components/PosIcon.vue";

const route = useRoute();
const appStore = useAppStore();

const currentPageTitle = computed(() => route.meta?.title || "Dashboard");
</script>

<template>
  <div class="breadcrumb-bar">
    <div class="breadcrumb-left">
      <RouterLink to="/" class="home-link">
        <PosIcon name="home" :size="14" color="#ffffff" />
        <span>Home</span>
      </RouterLink>
      <PosIcon name="chevron-right" :size="13" color="#d4d4d8" />
      <span class="current-crumb">{{ currentPageTitle }}</span>
    </div>
    <div class="branch-name">{{ appStore.branchName }}</div>
  </div>
</template>

<style scoped>
.breadcrumb-bar {
  height: 36px;
  background-color: #5b5b5b;
  color: #ffffff;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 18px;
  font-size: 13px;
}

.breadcrumb-left {
  display: flex;
  align-items: center;
  gap: 8px;
}

.home-link {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  color: #ffffff;
}

.home-link:hover {
  text-decoration: underline;
}

.current-crumb {
  color: #f4f4f5;
}

.branch-name {
  font-weight: 600;
  font-size: 14px;
  letter-spacing: 0.01em;
}
</style>
