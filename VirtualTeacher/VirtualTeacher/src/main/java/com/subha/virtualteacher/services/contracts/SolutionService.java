package com.subha.virtualteacher.services.contracts;


import com.subha.virtualteacher.models.Solution;
import com.subha.virtualteacher.models.User;

public interface SolutionService {

    void addSolutionGrade(Solution solution, User user, int courseId);
    void autoGradeSolution(Solution solution, User user, int courseID);
}
