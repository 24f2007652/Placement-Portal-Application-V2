import { createRouter, createWebHistory } from 'vue-router'
import Register from '@/views/RegisterPage.vue'
import Login from '@/views/LoginPage.vue'
import Admin from '@/views/AdminPage.vue'
import Company from '@/views/CompanyPage.vue'
import Student from '@/views/StudentPage.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {path:'/register', component:Register},
    {path:'/login', component:Login},
    {path:'/admin', component:Admin},
    {path:'/company', component:Company},
    {path:'/student', component:Student},
  ],
})

export default router
