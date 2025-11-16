<script setup lang="ts">
import { useRouter } from 'vue-router'

interface Props {
  tags: string[]
}

const props = defineProps<Props>()
const router = useRouter()

const navigateToTag = (tag: string) => {
  router.push({ 
    name: 'sites.index', 
    query: { tag } 
  })
}
</script>

<template>
  <section v-if="tags.length > 0" class="mb-8">
    <h2 class="text-xl font-semibold text-foreground mb-3">Tags</h2>
    <div class="flex flex-wrap gap-2">
      <button
        v-for="tag in tags"
        :key="tag"
        @click="navigateToTag(tag)"
        class="inline-flex items-center px-3 py-1 rounded-md text-sm font-medium bg-primary/10 text-primary hover:bg-primary/20 transition-colors border border-primary/20"
        :aria-label="`Filtrar por tag ${tag}`"
      >
        {{ tag }}
      </button>
    </div>
  </section>
</template>

