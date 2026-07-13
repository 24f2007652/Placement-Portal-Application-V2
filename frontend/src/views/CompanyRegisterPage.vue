<template>
  <div class="container align-items-center">
    <h1 class="m-5 text-center">Company registration</h1>

    <form @submit.prevent="register" class="form-control w-100 m-auto">
      <div>
        <label class="mb-2 mt-3">Company Name</label><br />
        <input
          class="form-control mb-2"
          type="text"
          v-model="formdata.company_name"
          required
          placeholder="Enter company name"
        />
      </div>

      <div>
        <label class="mb-2 mt-2">Email</label><br />
        <input
          class="form-control mb-3"
          type="email"
          v-model="formdata.email"
          required
          placeholder="Enter company email"
        />
      </div>

      <div>
        <label class="mb-2 mt-2">Password</label><br />
        <input
          class="form-control mb-3"
          type="password"
          v-model="formdata.password"
          required
          placeholder="Enter password"
        />
      </div>

      <div>
        <label class="mb-2 mt-2">HR Contact</label><br />
        <input
          class="form-control mb-3"
          type="text"
          v-model="formdata.hr_contact"
          required
          placeholder="Enter HR contact"
        />
      </div>

      <div>
        <label class="mb-2 mt-2">Profile</label><br />
        <input
          class="form-control mb-3"
          type="text"
          v-model="formdata.profile"
          required
          placeholder="Enter company profile"
        />
      </div>

      <div>
        <label class="mb-2 mt-2">Location</label><br />
        <input
          class="form-control mb-3"
          type="text"
          v-model="formdata.location"
          required
          placeholder="Enter company location"
        />
      </div>

      <div>
        <label class="mb-2 mt-2">Website</label><br />
        <input
          class="form-control mb-3"
          type="text"
          v-model="formdata.website"
          required
          placeholder="Enter company website"
        />
      </div>

      <button type="submit" class="btn btn-primary">Submit</button>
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
