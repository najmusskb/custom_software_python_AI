import { createRouter, createWebHistory } from "vue-router";
import DashboardView from "@/views/DashboardView.vue";
import SalesEntryView from "@/views/SalesEntryView.vue";
import ModuleView from "@/views/ModuleView.vue";
import ModuleHomeView from "@/views/ModuleHomeView.vue";
import CompanyProfileView from "@/views/CompanyProfileView.vue";
import BranchEntryView from "@/views/BranchEntryView.vue";
import CreateUserView from "@/views/CreateUserView.vue";
import LoginView from "@/views/LoginView.vue";
import NameEntryView from "@/views/NameEntryView.vue";
import PartyEntryView from "@/views/PartyEntryView.vue";
import ProductEntryView from "@/views/ProductEntryView.vue";
import { useAuthStore } from "@/stores/auth";
import { modules as moduleGroups } from "@/data/modules";

const modulePages = [
  // Sales
  { path: "/sales/pos-sale", name: "sales-pos-sale", title: "POS Sale", module: "Sales Module", icon: "sales", description: "Fast counter billing with barcode, discounts, and instant receipt printing." },
  { path: "/sales/return", name: "sales-return", title: "Sale Return", module: "Sales Module", icon: "sales", description: "Process customer returns, refunds, and exchange adjustments." },
  { path: "/sales/record", name: "sales-record", title: "Sales Record", module: "Sales Module", icon: "reports", description: "Browse and audit all sales transactions with filters and export." },
  { path: "/sales/stock", name: "sales-stock", title: "Stock", module: "Sales Module", icon: "package", description: "Live stock availability for sales team with rate and quantity view." },
  { path: "/sales/quotation-entry", name: "sales-quotation-entry", title: "Quotation Entry", module: "Sales Module", icon: "billing", description: "Create professional quotations for customers with valid-until terms." },
  { path: "/sales/invoice", name: "sales-invoice", title: "Sales Invoice", module: "Sales Module", icon: "billing", description: "Generate and print sales invoices with tax and payment details." },
  { path: "/sales/return-record", name: "sales-return-record", title: "Return Record", module: "Sales Module", icon: "reports", description: "Track all sales returns with reasons, dates, and refund status." },
  { path: "/sales/customer-due", name: "sales-customer-due", title: "Customer Due", module: "Sales Module", icon: "accounts", description: "Monitor outstanding customer balances and aging." },
  { path: "/sales/customer-ledger", name: "sales-customer-ledger", title: "Customer Ledger", module: "Sales Module", icon: "accounts", description: "Detailed debit/credit ledger for each customer account." },
  { path: "/sales/customer-list", name: "sales-customer-list", title: "Customer List", module: "Sales Module", icon: "hr", description: "Central customer directory with contact and credit information." },
  { path: "/sales/quotation-invoice", name: "sales-quotation-invoice", title: "Quotation Invoice", module: "Sales Module", icon: "billing", description: "Printable quotation invoice layout for customer sharing." },
  { path: "/sales/quotation-record", name: "sales-quotation-record", title: "Quotation Record", module: "Sales Module", icon: "reports", description: "History of all quotations with status and conversion tracking." },
  { path: "/sales/product-list", name: "sales-product-list", title: "Product List", module: "Sales Module", icon: "package", description: "Sales-ready product catalog with price and stock snapshot." },

  // Purchase
  { path: "/purchase/entry", name: "purchase-entry", title: "Purchase Entry", module: "Purchase Module", icon: "purchase", description: "Record supplier purchases and receive stock into inventory." },
  { path: "/purchase/return", name: "purchase-return", title: "Purchase Return", module: "Purchase Module", icon: "purchase", description: "Return items to suppliers and adjust payable balances." },
  { path: "/purchase/record", name: "purchase-record", title: "Purchase Record", module: "Purchase Module", icon: "reports", description: "Complete purchase history with supplier and payment status." },
  { path: "/purchase/asset-entry", name: "purchase-asset-entry", title: "Asset Entry", module: "Purchase Module", icon: "package", description: "Register business assets purchased outside regular stock." },
  { path: "/purchase/invoice-print", name: "purchase-invoice-print", title: "Invoice Print", module: "Purchase Module", icon: "billing", description: "Print purchase invoices and supplier vouchers." },
  { path: "/purchase/due-report", name: "purchase-due-report", title: "Due Report", module: "Purchase Module", icon: "accounts", description: "Supplier-wise outstanding dues and aging summary." },
  { path: "/purchase/payment-report", name: "purchase-payment-report", title: "Payment Report", module: "Purchase Module", icon: "accounts", description: "Track all payments made to suppliers by date and method." },
  { path: "/purchase/supplier-list", name: "purchase-supplier-list", title: "Supplier List", module: "Purchase Module", icon: "hr", description: "Supplier directory with contacts, terms, and balances." },
  { path: "/purchase/return-record", name: "purchase-return-record", title: "Return Record", module: "Purchase Module", icon: "reports", description: "Log of all purchase returns and supplier adjustments." },
  { path: "/purchase/reorder-list", name: "purchase-reorder-list", title: "Re-Order List", module: "Purchase Module", icon: "package", description: "Items below minimum stock level that need reordering." },

  // Accounts
  { path: "/accounts/expense-income-entry", name: "accounts-expense-income-entry", title: "Expense & Inc Entry", module: "Accounts Module", icon: "billing", description: "Record daily expenses and income vouchers with categories." },
  { path: "/accounts/bank-transactions", name: "accounts-bank-transactions", title: "Bank Transactions", module: "Accounts Module", icon: "accounts", description: "Manage deposits, withdrawals, and bank transfers." },
  { path: "/accounts/customer-payment", name: "accounts-customer-payment", title: "Customer Payment", module: "Accounts Module", icon: "accounts", description: "Receive and record customer due payments." },
  { path: "/accounts/supplier-payment", name: "accounts-supplier-payment", title: "Supplier Payment", module: "Accounts Module", icon: "accounts", description: "Pay supplier dues and record payment vouchers." },
  { path: "/accounts/cash-view", name: "accounts-cash-view", title: "Cash View", module: "Accounts Module", icon: "monitor", description: "Real-time cash in hand and daily cash movement summary." },
  { path: "/accounts/transaction-accounts", name: "accounts-transaction-accounts", title: "Transaction Accounts", module: "Accounts Module", icon: "accounts", description: "Chart of transaction accounts for income and expense heads." },
  { path: "/accounts/bank-accounts", name: "accounts-bank-accounts", title: "Bank Accounts", module: "Accounts Module", icon: "accounts", description: "Manage business bank accounts and opening balances." },
  { path: "/accounts/expense-income-report", name: "accounts-expense-income-report", title: "Expense & Inc Report", module: "Accounts Module", icon: "reports", description: "Period-wise expense and income analysis report." },
  { path: "/accounts/bank-transaction-report", name: "accounts-bank-transaction-report", title: "Bank Transaction Report", module: "Accounts Module", icon: "reports", description: "Detailed bank transaction history by account and date." },
  { path: "/accounts/bank-ledger", name: "accounts-bank-ledger", title: "Bank Ledger", module: "Accounts Module", icon: "reports", description: "Bank-wise ledger with running balance." },
  { path: "/accounts/cash-statement", name: "accounts-cash-statement", title: "Cash Statement", module: "Accounts Module", icon: "reports", description: "Cash inflow/outflow statement for selected period." },
  { path: "/accounts/balance-sheet", name: "accounts-balance-sheet", title: "Balance Sheet", module: "Accounts Module", icon: "reports", description: "Assets, liabilities, and equity snapshot." },

  // HR
  { path: "/hr/salary-payment", name: "hr-salary-payment", title: "Salary Payment", module: "HR & Payroll", icon: "billing", description: "Process monthly salary payments and generate payslips." },
  { path: "/hr/add-employee", name: "hr-add-employee", title: "Add Employee", module: "HR & Payroll", icon: "hr", description: "Register a new employee with role, contact, and salary info." },
  { path: "/hr/employee-list", name: "hr-employee-list", title: "Employee List", module: "HR & Payroll", icon: "hr", description: "Active employee directory with department and status." },
  { path: "/hr/inactive-list", name: "hr-inactive-list", title: "Inactive List", module: "HR & Payroll", icon: "hr", description: "Archived and inactive employee records." },
  { path: "/hr/add-designation", name: "hr-add-designation", title: "Add Designation", module: "HR & Payroll", icon: "administration", description: "Define job titles and designation levels." },
  { path: "/hr/add-department", name: "hr-add-department", title: "Add Department", module: "HR & Payroll", icon: "administration", description: "Create and manage company departments." },
  { path: "/hr/payment-report", name: "hr-payment-report", title: "Payment Report", module: "HR & Payroll", icon: "reports", description: "Salary disbursement history and payroll summaries." },

  // Reports
  { path: "/reports/profit-loss", name: "reports-profit-loss", title: "Profit & Loss Report", module: "Reports Module", icon: "reports", description: "Revenue, cost, and net profit analysis for selected period." },
  { path: "/reports/cash-view", name: "reports-cash-view", title: "Cash View", module: "Reports Module", icon: "monitor", description: "Cash position snapshot for reporting." },
  { path: "/reports/purchase-invoice", name: "reports-purchase-invoice", title: "Purchase Invoice", module: "Reports Module", icon: "billing", description: "Purchase invoice report with supplier and totals." },
  { path: "/reports/purchase-record", name: "reports-purchase-record", title: "Purchase Record", module: "Reports Module", icon: "reports", description: "Date-wise purchase record report." },
  { path: "/reports/supplier-due", name: "reports-supplier-due", title: "Supplier Due Report", module: "Reports Module", icon: "accounts", description: "Outstanding supplier dues summary." },
  { path: "/reports/supplier-ledger", name: "reports-supplier-ledger", title: "Supplier Ledger", module: "Reports Module", icon: "accounts", description: "Supplier-wise transaction ledger." },
  { path: "/reports/supplier-payment", name: "reports-supplier-payment-report", title: "Supplier Payment Report", module: "Reports Module", icon: "accounts", description: "Supplier payments made over a period." },
  { path: "/reports/supplier-list", name: "reports-supplier-list", title: "Supplier List", module: "Reports Module", icon: "hr", description: "Supplier master list report." },
  { path: "/reports/purchase-return-list", name: "reports-purchase-return-list", title: "Purchase Return List", module: "Reports Module", icon: "reports", description: "Purchase returns report by supplier and date." },
  { path: "/reports/sales-invoice", name: "reports-sales-invoice", title: "Sales Invoice", module: "Reports Module", icon: "billing", description: "Sales invoice report with customer and totals." },
  { path: "/reports/sales-record", name: "reports-sales-record", title: "Sales Record", module: "Reports Module", icon: "reports", description: "Date-wise sales record report." },
  { path: "/reports/sale-return-list", name: "reports-sale-return-list", title: "Sale Return List", module: "Reports Module", icon: "reports", description: "Sales return transactions report." },
  { path: "/reports/customer-due-list", name: "reports-customer-due-list", title: "Customer Due List", module: "Reports Module", icon: "accounts", description: "All customers with outstanding due balances." },
  { path: "/reports/customer-ledger", name: "reports-customer-ledger", title: "Customer Ledger", module: "Reports Module", icon: "accounts", description: "Customer transaction ledger report." },
  { path: "/reports/customer-payment-report", name: "reports-customer-payment-report", title: "Customer Payment Report", module: "Reports Module", icon: "accounts", description: "Customer payment collection report." },
  { path: "/reports/customer-list", name: "reports-customer-list", title: "Customer List", module: "Reports Module", icon: "hr", description: "Customer master list report." },
  { path: "/reports/quotation-invoice", name: "reports-quotation-invoice", title: "Quotation Invoice", module: "Reports Module", icon: "billing", description: "Quotation invoice print/report view." },
  { path: "/reports/quotation-record", name: "reports-quotation-record", title: "Quotation Record", module: "Reports Module", icon: "reports", description: "Quotation history report." },
  { path: "/reports/stock", name: "reports-stock", title: "Stock", module: "Reports Module", icon: "package", description: "Current stock valuation and quantity report." },
  { path: "/reports/expense-income-report", name: "reports-expense-income-report", title: "Expense & Inc Report", module: "Reports Module", icon: "reports", description: "Expense and income summary report." },
  { path: "/reports/bank-transaction-report", name: "reports-bank-transaction-report", title: "Bank Transaction Report", module: "Reports Module", icon: "reports", description: "Bank transactions report." },
  { path: "/reports/bank-ledger", name: "reports-bank-ledger", title: "Bank Ledger", module: "Reports Module", icon: "reports", description: "Bank ledger report." },
  { path: "/reports/cash-statement", name: "reports-cash-statement", title: "Cash Statement", module: "Reports Module", icon: "reports", description: "Cash statement report." },
  { path: "/reports/balance-sheet", name: "reports-balance-sheet", title: "Balance Sheet", module: "Reports Module", icon: "reports", description: "Balance sheet report." },
  { path: "/reports/employee-list", name: "reports-employee-list", title: "Employee List", module: "Reports Module", icon: "hr", description: "Employee directory report." },
  { path: "/reports/salary-payment-report", name: "reports-salary-payment-report", title: "Salary Payment Report", module: "Reports Module", icon: "billing", description: "Salary payment history report." },

  // Administration
  { path: "/admin/product-list", name: "admin-product-list", title: "Product List", module: "Administration", icon: "package", description: "Master product catalog with edit and status controls." },
  { path: "/admin/product-ledger", name: "admin-product-ledger", title: "Product Ledger", module: "Administration", icon: "reports", description: "Item-wise stock movement ledger." },
  { path: "/admin/damage-entry", name: "admin-damage-entry", title: "Damage Entry", module: "Administration", icon: "billing", description: "Record damaged or lost stock adjustments." },
  { path: "/admin/damage-list", name: "admin-damage-list", title: "Damage List", module: "Administration", icon: "reports", description: "History of damage and wastage entries." },

  // Monitor
  { path: "/monitor", name: "monitor", title: "Business Monitor", module: "Business Monitor", icon: "monitor", description: "Real-time business KPIs, branch activity, and alerts." },
];

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: "/login",
      name: "login",
      component: LoginView,
      meta: { title: "Login", public: true },
    },
    {
      path: "/",
      name: "dashboard",
      component: DashboardView,
      meta: { title: "Dashboard", module: "Dashboard", icon: "dashboard" },
    },
    {
      path: "/sales-entry",
      name: "sales-entry",
      component: SalesEntryView,
      meta: { title: "Sales Entry", module: "Sales Module", icon: "sales", description: "Create new sales with item selection, payment, and invoice." },
    },
    ...moduleGroups.map((m) => ({
      path: `/module/${m.id}`,
      name: `module-${m.id}`,
      component: ModuleHomeView,
      meta: { title: m.title, module: m.title, icon: m.icon, moduleId: m.id },
    })),
    {
      path: "/admin/company-profile",
      name: "admin-company-profile",
      component: CompanyProfileView,
      meta: {
        title: "Company Profile",
        module: "Administration",
        icon: "administration",
        description: "Business identity, logo, address, and invoice settings.",
      },
    },
    {
      path: "/admin/branch-entry",
      name: "admin-branch-entry",
      component: BranchEntryView,
      meta: {
        title: "Branch Entry",
        module: "Administration",
        icon: "administration",
        description: "Create and manage business branches and locations.",
      },
    },
    {
      path: "/admin/create-user",
      name: "admin-create-user",
      component: CreateUserView,
      meta: {
        title: "Create User",
        module: "Administration",
        icon: "hr",
        description: "Create system users and assign roles/permissions.",
      },
    },
    {
      path: "/admin/category-entry",
      name: "admin-category-entry",
      component: NameEntryView,
      meta: {
        title: "Category Entry",
        module: "Administration",
        icon: "administration",
        description: "Manage branch-wise product categories.",
        resource: "categories",
      },
    },
    {
      path: "/admin/unit-entry",
      name: "admin-unit-entry",
      component: NameEntryView,
      meta: {
        title: "Unit Entry",
        module: "Administration",
        icon: "administration",
        description: "Manage branch-wise measurement units.",
        resource: "units",
      },
    },
    {
      path: "/admin/area-entry",
      name: "admin-area-entry",
      component: NameEntryView,
      meta: {
        title: "Area Entry",
        module: "Administration",
        icon: "administration",
        description: "Manage branch-wise sales areas.",
        resource: "areas",
      },
    },
    {
      path: "/admin/customer-entry",
      name: "admin-customer-entry",
      component: PartyEntryView,
      meta: {
        title: "Customer Entry",
        module: "Administration",
        icon: "hr",
        description: "Create and update branch-wise customer profiles.",
        resource: "customers",
      },
    },
    {
      path: "/admin/supplier-entry",
      name: "admin-supplier-entry",
      component: PartyEntryView,
      meta: {
        title: "Supplier Entry",
        module: "Administration",
        icon: "hr",
        description: "Create and update branch-wise supplier profiles.",
        resource: "suppliers",
      },
    },
    {
      path: "/admin/product-entry",
      name: "admin-product-entry",
      component: ProductEntryView,
      meta: {
        title: "Product Entry",
        module: "Administration",
        icon: "package",
        description: "Add and manage products with pricing, SKU, and tax settings.",
      },
    },
    ...modulePages.map((p) => ({
      path: p.path,
      name: p.name,
      component: ModuleView,
      meta: {
        title: p.title,
        module: p.module,
        icon: p.icon,
        description: p.description,
      },
    })),
    { path: "/:pathMatch(.*)*", redirect: "/" },
  ],
  scrollBehavior() {
    return { top: 0 };
  },
});

router.beforeEach((to) => {
  const auth = useAuthStore();
  if (to.meta.public) {
    if (auth.isLoggedIn && to.name === "login") return { name: "dashboard" };
    return true;
  }
  if (!auth.isLoggedIn) {
    return { name: "login", query: { redirect: to.fullPath } };
  }
  return true;
});

export default router;
