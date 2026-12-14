using System.ComponentModel.DataAnnotations;

namespace E_CommerceApplication.Models
{
    public class Product
    {
        public int Id { get; set; }

        [Required(ErrorMessage = "The Name field is required.")]
        public string Name { get; set; }

        [Required(ErrorMessage = "The Description field is required.")]
        public string Description { get; set; }

        [Required(ErrorMessage = "The Image field is required.")]
        public string ImagePath { get; set; }

        public decimal Price { get; set; }
        public int Stock { get; set; }
    }


}
