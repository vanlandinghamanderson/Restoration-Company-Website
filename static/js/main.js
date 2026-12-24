import { createApp, ref } from 'https://cdn.jsdelivr.net/npm/vue@3.5.48/dist/vue.esm-browser.prod.js'

const heroEl = document.querySelector('#hero-carousel-app')
const total = heroEl.querySelectorAll('.hero__carousel-slide').length

createApp({
    setup() {
        const current = ref(0)

        setInterval(function () {
            current.value = (current.value + 1) % total
        }, 6000)

        return { current }
    }
}).mount(heroEl)
