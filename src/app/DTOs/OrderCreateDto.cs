using System.Collections.Generic;

namespace E_CommerceApplication.DTOs
{
    public class OrderCreateDto
    {
        public decimal TotalPrice { get; set; }
        public List<OrderItemDto> OrderItems { get; set; }  // Updated to OrderItemDto
    }

    public class OrderItemDto
    {
        public int ProductId { get; set; }
        public int Quantity { get; set; }
        public decimal Price { get; set; }
    }

}
