package com.subha.virtualteacher.services;

import com.subha.virtualteacher.exceptions.AuthorizationException;
import com.subha.virtualteacher.exceptions.EntityNotFoundException;
import com.subha.virtualteacher.models.Course;
import com.subha.virtualteacher.models.Solution;
import com.subha.virtualteacher.models.User;
import com.subha.virtualteacher.repositories.contracts.CourseDao;
import com.subha.virtualteacher.repositories.contracts.SolutionDao;
import com.subha.virtualteacher.services.contracts.SolutionService;
import org.springframework.stereotype.Service;

import java.io.BufferedReader;
import java.io.InputStreamReader;

@Service
public class SolutionServiceImpl implements SolutionService {
    public static final String NOT_CREATOR_EXCEPTION = "Only creator of the course can add grade";
    public static final String STUDENT_NOT_ENROLLED_ERROR = "Student is not enrolled for the course";

    private final CourseDao courseDao;
    private final SolutionDao solutionDao;

    public SolutionServiceImpl( CourseDao courseDao, SolutionDao solutionDao) {
        this.courseDao = courseDao;
        this.solutionDao = solutionDao;
    }

    @Override
    //TODO check Async annotation how its work
    public void addSolutionGrade(Solution solution, User user, int courseId) {

        Course course = courseDao.get(courseId);
        checkCreator(user, course);
        if (!courseDao.isUserEnrolled(solution.getUserId(), courseId)) {
            throw new EntityNotFoundException(STUDENT_NOT_ENROLLED_ERROR);
        }
        Solution existingSolution = solutionDao.getSolution(solution.getUserId(), solution.getLectureId());
        existingSolution.setGrade(solution.getGrade());
        solutionDao.addGrade(existingSolution);

    }

    private void checkCreator(User user, Course course) {
        if (course.getCreator().getUserId() != user.getUserId()) {
            throw new AuthorizationException(NOT_CREATOR_EXCEPTION);
        }
    }

    @Override
    public void autoGradeSolution(Solution solution, User user, int courseId)
    {
        Course course = courseDao.get(courseId);
        checkCreator(user, course);
        if (!courseDao.isUserEnrolled(solution.getUserId(), courseId)) {
            throw new EntityNotFoundException(STUDENT_NOT_ENROLLED_ERROR);
        }
        Solution existingSolution = solutionDao.getSolution(solution.getUserId(), solution.getLectureId());

        String email = user.getEmail();
        String solutionURL = existingSolution.getSolutionUrl();
        int autoGrade = runPythonAutograder(solutionURL, email);

        existingSolution.setGrade(autoGrade);
        solutionDao.addGrade(existingSolution);
    }

    private int runPythonAutograder(String solutionUrl, String email) {
        try {
            // Path to Python script
            String pythonScript = "D:\\MajorProject\\LMS\\VirtualTeacher - Python\\ClassGenie - AutoGrading System\\autograde.py";

            // Build process
            ProcessBuilder pb = new ProcessBuilder("python", pythonScript, solutionUrl, email);
            pb.redirectErrorStream(true);

            Process process = pb.start();

            // Capture output from Python
            BufferedReader reader = new BufferedReader(new InputStreamReader(process.getInputStream()));
            String line;
            StringBuilder output = new StringBuilder();
            while ((line = reader.readLine()) != null) {
                output.append(line);
            }

            int exitCode = process.waitFor();
            if (exitCode == 0) {
                return Integer.parseInt(output.toString().trim()); // grade returned by Python
            } else {
                throw new RuntimeException("Python script failed: " + output);
            }
        } catch (Exception e) {
            throw new RuntimeException("Error running autograder", e);
        }
    }

}
