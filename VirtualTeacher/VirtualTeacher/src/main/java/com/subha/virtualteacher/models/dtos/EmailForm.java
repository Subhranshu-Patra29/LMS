package com.subha.virtualteacher.models.dtos;

import jakarta.validation.constraints.Email;
import lombok.Data;

@Data
public class EmailForm {
    @Email(message = "Invalid email address.")
    private String email;

}
