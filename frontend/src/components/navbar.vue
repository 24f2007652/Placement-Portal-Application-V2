<template>
	<nav class="navbar bg-body-tertiary">
  <div class="container-fluid">
    <span class="navbar-brand mb-0 h1">Placement Portal </span>
    <button class="btn btn-danger" @click="logout">Logout</button>
  </div>
</nav>


</template>

<script>
export default {
    methods: {
        logout() {
            localStorage.removeItem('token');
            this.$router.push('/login');
        }
    },
}
</script>




