<script setup lang="ts">
import { ref } from 'vue'
import { Button } from '@/components/ui/button'

interface Props {
  shortDescription: string
  fullDescription: string
}

const props = defineProps<Props>()

const showFullDescription = ref(false)
</script>

<template>
  <section class="mb-8">
    <h2 class="text-xl font-semibold text-foreground mb-3">Descripción</h2>
    <div class="text-foreground">
      <p v-if="!showFullDescription" class="mb-2">
        {{ shortDescription }}
      </p>
      <p v-else class="mb-2">
        {{ fullDescription }}
      </p>
      <Button
        variant="link"
        class="p-0 h-auto text-sm"
        @click="showFullDescription = !showFullDescription"
      >
        {{ showFullDescription ? 'Ver menos' : 'Ver más' }}
      </Button>
    </div>
  </section>
</template>

