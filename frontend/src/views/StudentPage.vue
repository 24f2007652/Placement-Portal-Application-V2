<template>

    <h1>Student Dashboard</h1>
    
</template>

<script>
export default{
    methods:{
        checkUser(){
            const role = localStorage.getItem('role');

            if(role!='student'){
                alert("You are not an student!")
                this.$router.push('/login')
            }

        },
    },
    mounted(){
        this.checkUser();
    }
}


</script>