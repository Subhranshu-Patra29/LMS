package com.subha.virtualteacher.models.dtos;

import com.subha.virtualteacher.models.CourseDescription;
import jakarta.validation.constraints.*;
import lombok.*;


@NoArgsConstructor
@AllArgsConstructor
@Getter
@Setter
@EqualsAndHashCode
public class CourseDto {

    @NotBlank
    @Size(min = 5, max = 50)
    private String title;

    @Positive
    private int topicId;

    @NotBlank
    private String startingDate;

    private boolean isPublished;

    private double passingGrade;
    private CourseDescription description;


}
