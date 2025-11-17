<script setup lang="ts">
import HeroSection from '@/components/HeroSection.vue'
import Text from '@/components/Text.vue'
import ContentSection from '@/components/ContentSection.vue'
// import { useGetCurrentUserQuery } from '@/api/auth'
import { useGetAllSitesQuery } from '@/api/sites'

// const { data: currentUser } = useGetCurrentUserQuery()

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
</script>

<template>
  <HeroSection />

  <div id="highlight-sections" class="p-4 max-w-6xl mx-auto">
    <Text variant="h2" class="mt-8 mb-6 pb-2">Explora Nuestros Sitios</Text>

    <ContentSection
      title="Más visitados"
      :sites="mostViewed"
      :view-all-route="{ name: 'sites.index', query: { sort: 'visits' } }"
    />

    <ContentSection
      title="Mejor puntuados"
      :sites="betterRating"
      :view-all-route="{ name: 'sites.index', query: { sort: 'rating' } }"
    />

    <!-- <ContentSection
        v-if="currentUser"
        title="Favoritos"
        view-all-route-name="sites.index"
        :view-all-query="{ filter: 'favorites' }"
      /> -->

    <ContentSection
      title="Recientemente agregados"
      :sites="recent"
      :view-all-route="{ name: 'sites.index', query: { sort: 'recent' } }"
    />
  </div>
</template>
