<template>

<div class = "container">
    <form @submit.prevent="update()" class = "form-group">
      <div>
        <label>Name </label><br />
        <input class="form-control"type="text" v-model="formdata.student_name" required />
      </div>
      <div>
        <label>Branch </label><br />
        <input class="form-control" type="text" v-model="formdata.branch" required />
      </div>
      <div>
        <label>Education </label><br />
        <input class="form-control" type="text" v-model="formdata.education" required />
      </div>
      <div>
        <label>Skills </label><br />
        <input class="form-control" type="text" v-model="formdata.skills" required />
      </div>
      <div>
        <label>Resume Link </label><br />
        <input class="form-control" type="text" v-model="formdata.resume_link" required />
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
                student_name: this.student.student_name,
                branch: this.student.branch,
                education: this.student.education,
                skills: this.student.skills,
                resume_link: this.student.resume_link,
            },
            student_id: this.student.student_id,
        }
    },
    props : ['student'],
    methods:{
        
        async update(){
            const token = localStorage.getItem('token');

            const response = await axios.put(`http://127.0.0.1:5000/student/${this.student_id}` ,
                {
                    student_name : this.formdata.student_name,
                    branch : this.formdata.branch,
                    education : this.formdata.education,
                    skills : this.formdata.skills,
                    resume_link : this.formdata.resume_link,
                },
                {
                    headers: {
                        Authorization: `Bearer ${token}`,
                    },
                },
                
            )

        }



    }





}




</script>