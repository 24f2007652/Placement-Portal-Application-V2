<template>
  <div>
    <h1>Company registration</h1>
    <form @submit.prevent="register">
      <div>
        <label>Company name </label><br />
        <input type="text" v-model="formdata.company_name" required />
      </div>
      <div>
        <label>Email </label><br />
        <input type="email" v-model="formdata.email" required />
      </div>
      <div>
        <label>Password </label><br />
        <input type="password" v-model="formdata.password" required />
      </div>
      <div>
        <label>HR Contact </label><br />
        <input type="text" v-model="formdata.hr_contact" required />
      </div>
      <div>
        <label>Profile </label><br />
        <input type="text" v-model="formdata.profile" required />
      </div>
      <div>
        <label>Location </label><br />
        <input type="text" v-model="formdata.location" required />
      </div>
      <div>
        <label>Website </label><br />
        <input type="text" v-model="formdata.website" required />
      </div>
      <button type="submit">Submit</button>
    </form>
    <br />
  </div>
</template>

<script>
import axios from 'axios'
export default {
  data() {
    return {
      formdata: {
        email: '',
        password: '',
        company_name: '',
        hr_contact: '',
        profile: '',
        location: '',
        website: '',
      },
    }
  },

  methods: {
    async register() {
      try {
        const response = await axios.post('http://127.0.0.1:5000/company_register', this.formdata)
        localStorage.setItem('token', response.data.access_token)
        localStorage.setItem('role', response.data.role)
        console.log('Data send successfully: ', response.data)

        if (response.data.role == 'admin') {
          this.$router.push('/admin')
        } else if (response.data.role == 'company') {
          this.$router.push('/company')
        } else if (response.data.role == 'student') {
          this.$router.push('/student')
        }
      } catch (error) {
        console.error('Error sending data : ', error)
      }
    },
  },
}
</script>
