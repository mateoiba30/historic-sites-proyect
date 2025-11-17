import { createApp } from 'vue'
import { createPinia } from 'pinia'
import { QueryClient, VueQueryPlugin } from '@tanstack/vue-query'

import router from './router'
import App from './App.vue'

const app = createApp(App)

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      retry: false,
    },
  },
})

app.use(createPinia())
app.use(router)
app.use(VueQueryPlugin, {
    enableDevtoolsV6Plugin: true,
    queryClient,
})

app.mount('#app')
