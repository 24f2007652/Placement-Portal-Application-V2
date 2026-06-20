<template>
  <div>
    <h1>Student registration</h1>
    <form @submit.prevent="register">
      <div>
        <label>Name </label><br />
        <input type="text" v-model="formdata.name" required />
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
        <label>Branch </label><br />
        <input type="text" v-model="formdata.branch" required />
      </div>
      <div>
        <label>Education </label><br />
        <input type="text" v-model="formdata.education" required />
      </div>
      <div>
        <label>Skills </label><br />
        <input type="text" v-model="formdata.skills" required />
      </div>
      <div>
        <label>Resume Link </label><br />
        <input type="text" v-model="formdata.resume_link" required />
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
        name: '',
        branch: '',
        education: '',
        skills: '',
        resume_link: '',
      },
    }
  },

  methods: {
    async register() {
      try {
        const response = await axios.post('http://127.0.0.1:5000/student_register', this.formdata)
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
