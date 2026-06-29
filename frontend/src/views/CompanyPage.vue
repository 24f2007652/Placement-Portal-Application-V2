<script setup>
import placement_form from '@/components/placement_form.vue'
</script>

<template>
  <h1>Company Dashboard</h1>
  <button @click="toggleForm()" >New Drive</button>


  <placement_form v-if="showform"/>

  <h1 v-if="showPendingStatus">Approval Status Pending</h1>
</template>

<script>
import axios from 'axios'

export default {
  data() {
    return {
      approval_status: localStorage.getItem('approval_status'),
      showform:false,
    }
  },
  methods: {
    checkUser() {
      const role = localStorage.getItem('role')
      if (role != 'company') {
        alert('You are not company!')
        this.$router.push('/login')
      }
    },

    

    async getdetails() {
      const token = localStorage.getItem('token')
      const response = await axios.get('http://127.0.0.1:5000/company', {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      })

      const data = response.data
      localStorage.setItem('approval_status', data.approval_status)
      this.approval_status = data.approval_status

      if (this.approval_status === 'pending' || this.approval_status === 'rejected') {
        alert('Your approval is still pending. Please wait for the admin to approve your account.')
      }
    },

    toggleForm() {
      this.showform = !this.showform;
    },
  },

  computed: {
    showPendingStatus() {
      return this.approval_status === 'pending' || this.approval_status === 'rejected'
    },
  },

  mounted() {
    this.checkUser()
    this.getdetails()
  },

  components: {
    placement_form,
  },


}
</script>
