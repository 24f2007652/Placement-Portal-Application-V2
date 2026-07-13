<template>

<div class = "container">
    <form @submit.prevent="update()" class = "form-group">
      <div>
        <label>Email </label><br />
        <input class="form-control"type="email" v-model="formdata.student_email"  />
      </div>
      <div>
        <label>Password </label><br />
        <input class="form-control"type="password" v-model="formdata.student_password"  />
      </div>
      <div>
        <label>Name </label><br />
        <input class="form-control"type="text" v-model="formdata.student_name"  />
      </div>
      <div>
        <label>Branch </label><br />
        <select class="form-control" v-model="formdata.branch" >
          <option value="">Select Branch</option>
          <option v-for="branch in branches" :value="branch">
            {{ branch }}
          </option>
        </select>
      </div>
      <div>
        <label>Year </label><br />
        <input class="form-control"type="number" v-model="formdata.year"  />
      </div>
      <div>
        <label>CGPA </label><br />
        <input class="form-control"type="number" v-model="formdata.cgpa"  />
      </div>
      <div>
        <label>Education </label><br />
        <input class="form-control" type="text" v-model="formdata.education"  />
      </div>
      <div>
        <label>Skills </label><br />
        <input class="form-control" type="text" v-model="formdata.skills"  />
      </div>
      <div>
        <label>Resume Link </label><br />
        <input class="form-control mb-3" type="file" @change="selectFile"  />
      </div>
      <button class="btn btn-primary mt-3"type="submit">Submit</button>
    </form>
    <br />
</div>


</template>




<script>
import axios from 'axios';
export default{


    data(){

        return{
            formdata: {
                student_email : this.student.student_email,
                student_password : this.student.student_password,
                student_name: this.student.student_name,
                branch: this.student.branch,
                year : this.student.year,
                cgpa : this.student.CGPA,
                education: this.student.education,
                skills: this.student.skills,
                resume_link: null,
            },
            student_id: this.student.student_id,
        }
    },
    emits:['student_updated'],
    props : ['student','branches'],
    methods:{
        
        async update(){
            const token = localStorage.getItem('token');
            const payload = new FormData();

            payload.append('student_email', this.formdata.student_email);
            payload.append('student_password', this.formdata.student_password);
            payload.append('student_name', this.formdata.student_name);
            payload.append('branch', this.formdata.branch);
            payload.append('year', this.formdata.year);
            payload.append('cgpa', this.formdata.cgpa);
            payload.append('education', this.formdata.education);
            payload.append('skills', this.formdata.skills);
            payload.append('resume_link', this.formdata.resume_link);

            const response = await axios.put(`http://127.0.0.1:5000/student/${this.student_id}` ,
            payload,
        
                {
                    headers: {
                        Authorization: `Bearer ${token}`,
                        'Content-Type': 'multipart/form-data',

                    },
                },
                
            )

            this.$emit('student_updated')

        },

        selectFile(e){
            this.formdata.resume_link = e.target.files[0]
        }, 



    }





}




</script>