<template>
  <div class="container  align-items-center">
    <h1>Student registration</h1>
    <form @submit.prevent="register" class="form-control w-100 m-auto">
      <div>
        <label class="form-control mt-3">Name </label><br />
        <input class="form-control mb-2" type="text" v-model="formdata.name" required placeholder="Enter your name" />
      </div>
      <div>
        <label class="form-control mt-2">Email </label><br />
        <input class="form-control mb-3" type="email" v-model="formdata.email" required placeholder="Enter your email" />
      </div>
      <div>
        <label class="form-control mt-2">Password </label><br />
        <input class="form-control  mb-3" type="password" v-model="formdata.password" required  placeholder="Enter your password"/>
      </div>
      <div>
        <label class="form-control mt-2">Branch </label><br />
        <input class="form-control mb-3" type="text" v-model="formdata.branch" required />
      </div>
      <div>
        <label class="form-control mt-2">Education </label><br />
        <input class="form-control mb-3" type="text" v-model="formdata.education" required placeholder="Enter your education" />
      </div>
      <div>
        <label class="form-control mt-2">Skills </label><br />
        <input class="form-control mb-3" type="text" v-model="formdata.skills" required placeholder="Enter your skills"/>
      </div>
      <div>
        <label class="form-control mt-2">Resume Link </label><br />
        <input class="form-control mb-3" type="file" @change="selectFile" required />
      </div>
      <button type="submit" class="btn btn-primary ">Submit</button>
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
        resume_link: null,
      },
    }
  },

  methods: {
    async register() {
      try {
        const payload = new FormData()
        payload.append('email', this.formdata.email)
        payload.append('password', this.formdata.password)
        payload.append('name', this.formdata.name)
        payload.append('branch', this.formdata.branch)
        payload.append('education', this.formdata.education)
        payload.append('skills', this.formdata.skills)
        payload.append('resume_link', this.formdata.resume_link)

        const response = await axios.post(
          'http://127.0.0.1:5000/student_register',
          payload,
          {
            headers: {
              'Content-Type': 'multipart/form-data',
            },
          },
        )

        localStorage.setItem('token', response.data.access_token)
        localStorage.setItem('role', response.data.role)

        // const response = await axios.post('http://127.0.0.1:5000/student_register', this.formdata)
        // localStorage.setItem('token', response.data.access_token)
        // localStorage.setItem('role', response.data.role)
        // console.log('Data send successfully: ', response.data)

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

    selectFile(e){
    this.formdata.resume_link = e.target.files[0]
    }    
  },
}
</script>
