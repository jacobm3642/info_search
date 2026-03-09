$('#search-container').on('keydown', function(e) {
  if (e.key === 'Enter') {
    search();
  }
});

function hello_world() {
  text_box.innerhtml = "hello";    
}

function search() {
  value = $("#main-search").val();
  if (value == "") return;
  window.location.href =  "search/?query=" + value + "&count=1"
}