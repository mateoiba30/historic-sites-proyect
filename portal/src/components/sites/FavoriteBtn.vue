<script setup lang="ts">
import type { Site } from '@/api/_generated'

import { computed } from 'vue'

import { Heart } from 'lucide-vue-next'

import { Button } from '@/components/ui/button'
import { Spinner } from '@/components/ui/spinner'

import {
  useAddSiteToFavoritesMutation,
  useCheckIfSiteIsFavoriteQuery,
  useRemoveSiteFromFavoritesMutation,
} from '@/api/sites'
import { useGoogleAuthWithRedirect } from '@/composables/useGoogleAuthWithRedirect'
import { useAuthStore } from '@/stores'

const props = defineProps<{
  site: Site
}>()

const authStore = useAuthStore()
const { data, isLoading, isEnabled } = useCheckIfSiteIsFavoriteQuery(
  () => props.site.id,
)
const addStiteToFavoritesMutation = useAddSiteToFavoritesMutation()
const removeSiteFromFavoritesMutation = useRemoveSiteFromFavoritesMutation()

const { loginWithRedirectToCurrentPath } = useGoogleAuthWithRedirect()

const isFavorite = computed(
  () => isEnabled.value && !isLoading.value && data.value === true,
)

function handleClick() {
  if (authStore.isFetchingUser) return
  if (!authStore.isAuthenticated) return void loginWithRedirectToCurrentPath()

  if (isFavorite.value) {
    void removeSiteFromFavoritesMutation.mutateAsync(props.site.id)
  } else {
    void addStiteToFavoritesMutation.mutateAsync(props.site.id)
  }
}
</script>

<template>
  <Button
    variant="ghost"
    size="icon-lg"
    :class="['hover:text-rose-400', { 'text-rose-500': isFavorite }]"
    @click="handleClick"
    :disabled="isLoading"
  >
    <Spinner v-if="isLoading" />
    <Heart v-else :fill="isFavorite ? 'currentColor' : 'none'" />
  </Button>
</template>
