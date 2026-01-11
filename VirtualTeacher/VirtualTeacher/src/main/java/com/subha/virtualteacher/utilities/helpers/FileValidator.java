package com.subha.virtualteacher.utilities.helpers;

import com.subha.virtualteacher.exceptions.UnsupportedFileTypeException;
import org.springframework.web.multipart.MultipartFile;

import java.util.HashSet;
import java.util.Set;


public class FileValidator {

    private static final Set<String> acceptableSolutionFormats = new HashSet<>(Set.of("application/vnd.openxmlformats-officedocument.wordprocessingml.document", "text/plain","application/pdf"));

    private static final Set<String> acceptablePhotoFormats = new HashSet<>(Set.of("image/png","image/jpg","image/jpeg"));

    public static boolean fileTypeValidator(MultipartFile file, String... fileTypes) {
        if (file==null){
            throw new UnsupportedFileTypeException();
        }

        String contentType = file.getContentType();
        if(contentType == null)
            throw new UnsupportedFileTypeException(file.getContentType());

        for(String fileType : fileTypes)
        {
            if ((fileType.equalsIgnoreCase("text") || fileType.equalsIgnoreCase("pdf")) && acceptableSolutionFormats.contains(contentType)) {
                return true;
            }
            if (fileType.equalsIgnoreCase("picture") && acceptablePhotoFormats.contains(file.getContentType())) {
                return true;
            }
        }
        throw new UnsupportedFileTypeException(file.getContentType());

    }

}
