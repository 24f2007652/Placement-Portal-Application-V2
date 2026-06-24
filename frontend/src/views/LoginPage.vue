<template>
  <div>
    <h3>Login</h3>
    <form @submit.prevent="login">
      <div>
        <label>Email </label><br>
        <input type="email" v-model="formdata.email" required />
      </div>
      <div>
        <label>Password </label><br>
        <input type="password" v-model="formdata.password" required />
      </div>
      <button type="submit">Submit</button>
    </form>
    <br />
    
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