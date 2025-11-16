import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      component: () => import('@/pages/home/HomePage.vue'),
    },
    {
      path: '/sites',
      name: 'sites.index',
      component: () => import('@/pages/sites/SitesIndexPage.vue'),
    },
    {
      path: '/sitio/:id',
      name: 'SiteDetail',
      component: () => import('@/pages/sites/SitesDetail.vue'),
    },
  ],
})

export default router
