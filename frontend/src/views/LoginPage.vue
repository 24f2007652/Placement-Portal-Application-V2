<template>
  <div class="container mt-5" style="max-width: 400px;">
    <h2 class="text-center mb-4">Login</h2>

    <form @submit.prevent="login">

        <div class="mb-3">
            <label class="form-label">Email</label>
            <input
                type="email"
                class="form-control"
                v-model="formdata.email"
                required
            >
        </div>

        <div class="mb-3">
            <label class="form-label">Password</label>
            <input
                type="password"
                class="form-control"
                v-model="formdata.password"
                required
            >
        </div>

        <button type="submit" class="btn btn-primary w-100">
            Login
        </button>

    </form>
</div>
</template>

<script>
import axios from 'axios';
export default{
    data() {
        return {

            formdata :{
                    email: "",
                    password: "",
            },


        }
    },

    methods:{

        async login(){
            try{
                const response = await axios.post('http://127.0.0.1:5000/login', this.formdata);
                localStorage.setItem('token', response.data.access_token);
                localStorage.setItem('role', response.data.role)
                console.log("Data sent successfully: ", response.data);

                if(response.data.role == 'admin'){
                    this.$router.push('/admin');
                }
                else if(response.data.role == 'company'){
                    localStorage.setItem('approval_status', response.data.approval_status);
                    this.$router.push('/company');
                }
                else if(response.data.role == 'student'){
                    this.$router.push('/student');
                }


            }
            catch(error){
                console.error("Error sending data: ",error);
            }

        }


    },

  

    
}
</script>