import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
    plugins: [react()],
    base: './',
    build: {
        rollupOptions: {
            input: {
                index: 'index.html',
                chronologie: 'chronologie.html',
                bau: 'bau.html',
                perspektiven: 'perspektiven.html',
                rechner: 'rechner.html',
                quellen: 'quellen.html',
                impressum: 'impressum.html',
            },
        },
    },
})