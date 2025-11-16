import { createRouter, createWebHistory } from 'vue-router'
import HomePage from '@/pages/home/HomePage.vue'
import SitesIndexPage from '@/pages/sites/SitesIndexPage.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      component: HomePage,
    },
    {
      path: '/sites',
      name: 'sites.index',
      component: SitesIndexPage,
    },
    {
      //solo para pruebas de componentes, eliminar en version final
      path: '/playground',
      name: 'playground',
      component: () => import('@/pages/PlaygroundView.vue')
    },
    {
      path: '/sitio/:id',
      name: 'SiteDetail',
      component: () => import('@/pages/sites/SitesDetail.vue')
    },

  ],
})

export default router
