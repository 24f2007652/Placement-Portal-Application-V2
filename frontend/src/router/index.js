import { createRouter, createWebHistory } from 'vue-router'
import CompanyRegister from '@/views/CompanyRegisterPage.vue'
import StudentRegister from '@/views/StudentRegisterPage.vue'
import Login from '@/views/LoginPage.vue'
import Admin from '@/views/AdminPage.vue'
import Company from '@/views/CompanyPage.vue'
import Student from '@/views/StudentPage.vue'
import StudentApplication from '@/views/student_application.vue'
import admin_student_details from '@/views/admin_student_details.vue'
import Homepage from '@/views/Homepage.vue'
const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {path:'/company_register', component:CompanyRegister},
    {path:'/student_register', component: StudentRegister},
    {path:'/login', component:Login},
    {path:'/admin', component:Admin},
    {path:'/company', component:Company},
    {path:'/student', component:Student},
    {path:'/student_application', component:StudentApplication},
    {path : '/admin_student_details', component:admin_student_details},
    {path:'/', component:Homepage}
  ],
})

export default router
