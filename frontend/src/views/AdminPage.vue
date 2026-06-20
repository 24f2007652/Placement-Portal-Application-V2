<template>

    <h1>Admin Dashboard</h1>
</template>

<script>
export default{
    methods:{
        checkUser(){
            const role = localStorage.getItem('role');

            if(role!='admin'){
                alert("You are not an admin!")
                this.$router.push('/login')
            }

        },
    },
    mounted(){
        this.checkUser();
    }
}


</script>