<script setup lang="ts">
import { useGetAllSitesQuery, useGetFavoriteSitesQuery } from '@/api/sites'
import ContentSection from '@/components/ContentSection.vue'
import HeroSection from '@/components/HeroSection.vue'
import Text from '@/components/Text.vue'
import { loginWithRedirectTo } from '@/composables/useGoogleAuthWithRedirect'
import { useAuthStore } from '@/stores'

const authStore = useAuthStore()

const mostViewed = useGetAllSitesQuery({
  orderBy: 'most_viewed',
  perPage: 10,
  page: 1,
})

const betterRating = useGetAllSitesQuery({
  orderBy: 'rating-5-1',
  perPage: 10,
  page: 1,
})

const recent = useGetAllSitesQuery({
  orderBy: 'latest',
  perPage: 10,
  page: 1,
})

const favorites = useGetFavoriteSitesQuery({ perPage: 10, page: 1 })
</script>

<template>
  <HeroSection />

  <div id="highlight-sections" class="p-4 max-w-6xl mx-auto">
    <Text variant="h2" class="mt-8 mb-6 pb-2">Explora Nuestros Sitios</Text>

    <ContentSection
      title="Más visitados"
      :sites="mostViewed"
      :view-all-route="{
        name: 'sites.index',
        query: { orderBy: 'most_viewed' },
      }"
    />

    <ContentSection
      title="Mejor puntuados"
      :sites="betterRating"
      :view-all-route="{
        name: 'sites.index',
        query: { orderBy: 'rating-5-1' },
      }"
    />

    <div id="favorites">
      <ContentSection
        v-if="authStore.isAuthenticated"
        title="Favoritos"
        :sites="favorites"
        :view-all-route="{ name: 'sites.index', query: { favorites: 'true' } }"
      />
      <section v-else-if="!authStore.isFetchingUser" class="mb-10">
        <Text variant="h3" class="mb-4 text-2xl font-semibold">
          Tus favoritos
        </Text>
        <div class="border rounded-xl px-6 py-8 bg-card">
          <Text as="p" variant="h4" class="font-normal">
            <a
              class="underline text-primary-100 cursor-pointer hover:text-primary/80"
              @click="() => loginWithRedirectTo('/#favorites')"
            >
              Inicia sesión</a
            >
            para ver tus sitios favoritos.
          </Text>
        </div>
      </section>
    </div>

    <ContentSection
      title="Recientemente agregados"
      :sites="recent"
      :view-all-route="{ name: 'sites.index', query: { orderBy: 'latest' } }"
    />
  </div>
</template>
