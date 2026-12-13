<script setup>
import { computed, ref } from "vue";
import { useRouter } from "vue-router";
import PosIcon from "@/components/PosIcon.vue";

const router = useRouter();

const itemSearch = ref("");
const activeCategory = ref("All");
const customerName = ref("Walk-in Customer");
const paymentMethod = ref("Cash");
const discountAmount = ref(0);
const savedBanner = ref("");

const categories = ["All", "Grocery", "Beverages", "Dairy", "Snacks"];

const catalog = [
  { id: "SKU-101", name: "Miniket Rice 25kg", category: "Grocery", price: 1850, stock: 42, pill: "bg-amber-100 text-amber-800" },
  { id: "SKU-102", name: "Soybean Oil 5L", category: "Grocery", price: 890, stock: 28, pill: "bg-amber-100 text-amber-800" },
  { id: "SKU-103", name: "Fresh Milk Powder 1kg", category: "Dairy", price: 780, stock: 19, pill: "bg-yellow-100 text-yellow-800" },
  { id: "SKU-104", name: "Ispahani Mirzapore Tea 400g", category: "Beverages", price: 240, stock: 64, pill: "bg-emerald-100 text-emerald-700" },
  { id: "SKU-105", name: "Sugar Refined 1kg", category: "Grocery", price: 135, stock: 85, pill: "bg-amber-100 text-amber-800" },
  { id: "SKU-106", name: "Mango Juice 1L", category: "Beverages", price: 120, stock: 34, pill: "bg-emerald-100 text-emerald-700" },
  { id: "SKU-107", name: "Butter Cookies Tin", category: "Snacks", price: 320, stock: 22, pill: "bg-orange-100 text-orange-700" },
  { id: "SKU-108", name: "Cheese Slices 200g", category: "Dairy", price: 260, stock: 14, pill: "bg-yellow-100 text-yellow-800" },
];

const cart = ref([
  { id: "SKU-101", name: "Miniket Rice 25kg", price: 1850, qty: 1 },
  { id: "SKU-104", name: "Ispahani Mirzapore Tea 400g", price: 240, qty: 2 },
]);

const filteredCatalog = computed(() =>
  catalog.filter((item) => {
    const matchesCat = activeCategory.value === "All" || item.category === activeCategory.value;
    const q = itemSearch.value.trim().toLowerCase();
    const matchesQuery =
      !q || item.name.toLowerCase().includes(q) || item.id.toLowerCase().includes(q);
    return matchesCat && matchesQuery;
  })
);

const subtotal = computed(() =>
  cart.value.reduce((sum, item) => sum + item.price * item.qty, 0)
);

const netPayable = computed(() =>
  Math.max(0, subtotal.value - (Number(discountAmount.value) || 0))
);

function addToCart(product) {
  const existing = cart.value.find((c) => c.id === product.id);
  if (existing) {
    existing.qty += 1;
  } else {
    cart.value.push({ id: product.id, name: product.name, price: product.price, qty: 1 });
  }
}

function updateQty(item, delta) {
  item.qty += delta;
  if (item.qty <= 0) {
    cart.value = cart.value.filter((c) => c.id !== item.id);
  }
}

function clearCart() {
  cart.value = [];
  discountAmount.value = 0;
  savedBanner.value = "";
}

function completeSale() {
  if (!cart.value.length) return;
  savedBanner.value = `Invoice saved (${paymentMethod.value}) — Total ৳${netPayable.value.toLocaleString()}`;
  cart.value = [];
  discountAmount.value = 0;
}
</script>

<template>
  <div class="space-y-2.5 flex flex-col">
    <!-- Golden POS Terminal Toolbar -->
    <div
      class="flex flex-wrap items-center justify-between gap-2 rounded-md border border-amber-200/80 bg-white px-3 py-1.5 shadow-2xs"
    >
      <div class="flex items-center gap-2">
        <span class="flex h-7.5 w-7.5 items-center justify-center rounded bg-gradient-to-br from-[#b45309] via-[#d97706] to-[#f59e0b] text-white shadow-2xs">
          <PosIcon name="sales" :size="15" />
        </span>
        <div>
          <h1 class="font-display text-sm font-bold text-slate-800">POS Billing Terminal (F2)</h1>
        </div>
      </div>

      <div class="flex items-center gap-1.5">
        <button
          type="button"
          class="rounded border border-amber-200 bg-amber-50 px-2.5 py-1 text-xs font-semibold text-amber-800 hover:bg-amber-100 cursor-pointer"
          @click="router.push('/sales-record')"
        >
          Sales Register (F3)
        </button>
        <button
          type="button"
          class="rounded border border-orange-200 bg-orange-50 px-2.5 py-1 text-xs font-semibold text-orange-700 hover:bg-orange-100 cursor-pointer"
          @click="router.push('/')"
        >
          Dashboard (Alt+H)
        </button>
      </div>
    </div>

    <div
      v-if="savedBanner"
      class="rounded-md border border-emerald-300 bg-gradient-to-r from-emerald-50 to-teal-50 px-3 py-2 text-xs font-bold text-emerald-700"
    >
      {{ savedBanner }}
    </div>

    <!-- Split-Pane Desktop POS Workspace -->
    <div class="grid grid-cols-1 gap-2.5 lg:grid-cols-12">
      <!-- Left: Barcode Search & Product Grid -->
      <div class="lg:col-span-7 rounded-md border border-amber-200/80 bg-white flex flex-col overflow-hidden shadow-2xs">
        <div class="p-2.5 border-b border-amber-100 bg-gradient-to-r from-amber-50/80 to-yellow-50/50 space-y-2">
          <div class="relative">
            <span class="pointer-events-none absolute inset-y-0 left-2.5 flex items-center text-amber-600">
              <PosIcon name="search" :size="14" />
            </span>
            <input
              v-model="itemSearch"
              type="text"
              placeholder="Scan barcode or search item SKU / name..."
              class="w-full rounded border border-amber-200 bg-white py-1.5 pl-8 pr-3 text-xs text-slate-700 focus:border-amber-500 focus:outline-none"
            />
          </div>

          <div class="flex flex-wrap gap-1.5">
            <button
              v-for="cat in categories"
              :key="cat"
              type="button"
              :class="[
                'rounded px-2.5 py-1 text-[11px] font-semibold transition-colors cursor-pointer',
                activeCategory === cat
                  ? 'bg-gradient-to-r from-[#b45309] via-[#d97706] to-[#f59e0b] text-white shadow-2xs'
                  : 'border border-amber-200/80 bg-white text-slate-600 hover:border-amber-400 hover:text-amber-700',
              ]"
              @click="activeCategory = cat"
            >
              {{ cat }}
            </button>
          </div>
        </div>

        <div class="p-2.5 grid grid-cols-2 sm:grid-cols-3 xl:grid-cols-4 gap-2">
          <button
            v-for="prod in filteredCatalog"
            :key="prod.id"
            type="button"
            class="rounded-md border border-amber-200/70 bg-gradient-to-b from-white to-amber-50/35 p-2.5 text-left hover:border-amber-400 hover:shadow-sm transition-shadow cursor-pointer flex flex-col justify-between"
            @click="addToCart(prod)"
          >
            <div>
              <div class="flex items-center justify-between gap-1">
                <span class="text-[10px] font-bold text-amber-700">{{ prod.id }}</span>
                <span :class="['rounded px-1.5 py-0.5 text-[9px] font-bold', prod.pill]">
                  {{ prod.category }}
                </span>
              </div>
              <p class="mt-1 text-xs font-semibold text-slate-700 line-clamp-2">
                {{ prod.name }}
              </p>
            </div>
            <div class="mt-2.5 flex items-center justify-between pt-1.5 border-t border-amber-100">
              <span class="text-xs font-extrabold text-amber-700 tabular-nums">৳{{ prod.price }}</span>
              <span class="text-[10px] text-emerald-600 font-bold">Qty: {{ prod.stock }}</span>
            </div>
          </button>
        </div>
      </div>

      <!-- Right: Docked Invoice Cart & Payment Panel -->
      <div class="lg:col-span-5 rounded-md border border-amber-200/80 bg-white flex flex-col overflow-hidden shadow-2xs">
        <div class="px-3 py-2 border-b border-amber-100 bg-gradient-to-r from-amber-50 to-yellow-50/60 flex items-center justify-between">
          <span class="text-xs font-bold uppercase tracking-wider text-amber-800">
            Current Invoice
          </span>
          <button
            type="button"
            class="text-[11px] font-bold text-rose-600 hover:underline cursor-pointer"
            @click="clearCart"
          >
            Clear Cart
          </button>
        </div>

        <div class="p-2.5 grid grid-cols-2 gap-2 border-b border-amber-100/70 bg-[#fffdf8]">
          <div>
            <label class="block text-[10px] font-bold uppercase text-amber-800/60 mb-0.5">
              Customer
            </label>
            <input
              v-model="customerName"
              type="text"
              class="w-full rounded border border-amber-200 bg-white px-2 py-1 text-xs text-slate-700 focus:border-amber-500 focus:outline-none"
            />
          </div>
          <div>
            <label class="block text-[10px] font-bold uppercase text-amber-800/60 mb-0.5">
              Payment Mode
            </label>
            <select
              v-model="paymentMethod"
              class="w-full rounded border border-amber-200 bg-white px-2 py-1 text-xs text-slate-700 focus:border-amber-500 focus:outline-none"
            >
              <option>Cash</option>
              <option>bKash / Nagad</option>
              <option>Card</option>
              <option>Credit Due</option>
            </select>
          </div>
        </div>

        <div class="flex-1 overflow-x-auto">
          <table class="w-full text-left text-xs border-collapse">
            <thead class="bg-[#fffaf0] text-[10px] font-bold uppercase text-amber-900/70 border-b border-amber-100">
              <tr class="divide-x divide-amber-100/70">
                <th class="px-2.5 py-1.5">Item</th>
                <th class="px-2 py-1.5 text-center">Qty</th>
                <th class="px-2.5 py-1.5 text-right">Total</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-amber-100/60">
              <tr v-for="item in cart" :key="item.id" class="divide-x divide-amber-100/60">
                <td class="px-2.5 py-2">
                  <p class="font-semibold text-slate-700">{{ item.name }}</p>
                  <p class="text-[10px] text-slate-400">৳{{ item.price }} each</p>
                </td>
                <td class="px-2 py-2">
                  <div class="flex items-center justify-center gap-1">
                    <button
                      type="button"
                      class="h-5 w-5 rounded border border-rose-200 bg-rose-50 font-bold text-rose-600 hover:bg-rose-100 cursor-pointer"
                      @click="updateQty(item, -1)"
                    >
                      -
                    </button>
                    <span class="w-5 text-center font-bold tabular-nums">{{ item.qty }}</span>
                    <button
                      type="button"
                      class="h-5 w-5 rounded border border-emerald-200 bg-emerald-50 font-bold text-emerald-600 hover:bg-emerald-100 cursor-pointer"
                      @click="updateQty(item, 1)"
                    >
                      +
                    </button>
                  </div>
                </td>
                <td class="px-2.5 py-2 text-right font-bold text-amber-700 tabular-nums">
                  ৳{{ (item.price * item.qty).toLocaleString() }}
                </td>
              </tr>
              <tr v-if="cart.length === 0">
                <td colspan="3" class="px-4 py-8 text-center text-slate-400">
                  Click any product on the left to add to invoice.
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="border-t border-amber-100 bg-gradient-to-b from-amber-50/60 to-white p-3 space-y-2">
          <div class="flex items-center justify-between text-xs text-slate-600">
            <span>Subtotal</span>
            <span class="font-semibold tabular-nums">৳{{ subtotal.toLocaleString() }}</span>
          </div>
          <div class="flex items-center justify-between text-xs text-slate-600">
            <span>Discount (৳)</span>
            <input
              v-model.number="discountAmount"
              type="number"
              min="0"
              class="w-24 rounded border border-amber-200 bg-white px-2 py-0.5 text-right text-xs font-semibold tabular-nums focus:border-amber-500 focus:outline-none"
            />
          </div>
          <div class="flex items-center justify-between pt-1.5 border-t border-amber-200/70">
            <span class="font-display text-sm font-bold text-slate-800">Net Payable</span>
            <span class="font-display text-lg font-extrabold text-amber-700 tabular-nums">
              ৳{{ netPayable.toLocaleString() }}
            </span>
          </div>

          <button
            type="button"
            class="w-full rounded-md bg-gradient-to-r from-[#b45309] via-[#d97706] to-[#f59e0b] py-2 text-xs font-bold text-white shadow-xs hover:from-[#92400e] hover:to-[#d97706] transition-colors cursor-pointer disabled:opacity-50"
            :disabled="cart.length === 0"
            @click="completeSale"
          >
            Complete &amp; Print Invoice
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
