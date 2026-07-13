<script setup>

import Navbar from './components/navbar.vue'
</script>

<template>
  <Navbar v-if="!['/', '/login', '/company_register', '/student_register'].includes($route.path)" />
  
  <RouterView />
</template>

<style scoped></style>
