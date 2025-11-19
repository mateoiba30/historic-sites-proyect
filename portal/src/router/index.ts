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
      path: '/sitio/:siteId(\\d+)',
      name: 'sites.show',
      component: () => import('@/pages/sites/SitesShowPage.vue'),
    },
    {
      path: '/usuario',
      name: 'user',
      component: () => import('@/pages/user/UserPage.vue'),
    },
  ],
})

export default router
