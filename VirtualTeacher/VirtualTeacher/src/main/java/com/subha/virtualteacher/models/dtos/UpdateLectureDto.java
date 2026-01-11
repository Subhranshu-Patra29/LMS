package com.subha.virtualteacher.models.dtos;

import com.subha.virtualteacher.models.LectureDescription;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Size;
import lombok.AllArgsConstructor;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;
import org.hibernate.validator.constraints.Length;
import org.springframework.web.multipart.MultipartFile;

@NoArgsConstructor
@AllArgsConstructor
@Getter
@Setter
public class UpdateLectureDto {
    @NotNull
    @Size(min = 5, max = 50)
    private String title;

    @NotNull
    @NotBlank
    @Length(min = 10,max = 2048)
    private String videoUrl;

    private LectureDescription description;
    private MultipartFile assignment;
}
