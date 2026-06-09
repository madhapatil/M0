// Legacy admin page. No build step has consumed this since 2022.
function previewLabel() {
  var name = document.getElementById('customer_name').value;
  document.getElementById('preview').innerHTML = '<h3>Label for ' + name + '</h3>';
}
