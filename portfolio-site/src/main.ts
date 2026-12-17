import { createApp } from 'vue'
import { createHead } from '@unhead/vue'
import router from './router'
import App from './App.vue'
import { applySeo } from './seo'
import './style.css'

const head = createHead()

createApp(App).use(head).use(router).mount('#app')

router.afterEach((to) => applySeo(head, to))
router.isReady().then(() => applySeo(head, router.currentRoute.value))
