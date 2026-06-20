<template>

    <h1>Company Dashboard</h1>
</template>

<script>
export default{
    methods:{
        checkUser(){
            const role = localStorage.getItem('role');

            if(role!='company'){
                alert("You are not company!")
                this.$router.push('/login')
            }

        },
    },
    mounted(){
        this.checkUser();
    }
}


</script>