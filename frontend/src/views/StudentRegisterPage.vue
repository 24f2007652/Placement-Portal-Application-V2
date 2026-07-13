<template>
  <div class="container  align-items-center">
    <h1 class="m-5 text-center">Student registration</h1>
    <form @submit.prevent="register" class="form-control w-100 m-auto">
      <div>
        <label class =" mb-2 mt-3">Name </label><br />
        <input class="form-control mb-2" type="text" v-model="formdata.name" required placeholder="Enter your name" />
      </div>
      <div>
        <label class =" mb-2 mt-2">Email </label><br />
        <input class="form-control mb-3" type="email" v-model="formdata.email" required placeholder="Enter your email" />
      </div>
      <div>
        <label class =" mb-2 mt-2">Password </label><br />
        <input class="form-control  mb-3" type="password" v-model="formdata.password" required  placeholder="Enter your password"/>
      </div>
      <div>
        <label class =" mb-2 mt-2">Branch </label><br />
        <select class="form-control mb-3" v-model="formdata.branch" required>
          <option value="" disabled>Select your branch</option>
          <option value="computer">Computer Science</option>
          <option value="mechanical">Mechanical</option>
          <option value="civil">Civil</option>
          <option value="it">Information Technology</option>
          <option value="AI_ML">AI & ML</option>
          <option value="data_science">Data Science</option>
        </select>
      </div>
      <div>
        <label class =" mb-2 mt-2">CGPA </label><br />
        <input class="form-control mb-3" type="text" v-model="formdata.cgpa" required placeholder="Enter your CGPA" />
      </div>
      <div>
        <label class =" mb-2 mt-2">Year </label><br />
        <input class="form-control mb-3" type="number" v-model="formdata.year" required placeholder="Enter your year" />
      </div>
      <div>
        <label class =" mb-2 mt-2">Education </label><br />
        <input class="form-control mb-3" type="text" v-model="formdata.education" required placeholder="Enter your education" />
      </div>
      <div>
        <label class =" mb-2 mt-2">Skills </label><br />
        <input class="form-control mb-3" type="text" v-model="formdata.skills" required placeholder="Enter your skills"/>
      </div>
      <div>
        <label class =" mb-2 mt-2">Resume Link </label><br />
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
        year: '',
        cgpa: '',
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
        payload.append('year', this.formdata.year)
        payload.append('cgpa', this.formdata.cgpa)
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
