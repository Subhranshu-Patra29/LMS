package com.subha.virtualteacher.services.contracts;

import com.subha.virtualteacher.models.Solution;
import org.springframework.core.io.Resource;
import org.springframework.web.multipart.MultipartFile;

import java.nio.file.Path;
import java.util.List;
import java.util.stream.Stream;

public interface StorageService {
    void init();

    String store(MultipartFile file);

    Stream<Path> loadAll();

    Path loadAbsolutFilePath(String filename);
    void delete(String filename);

    Resource loadAsResource(String filename);
    void deleteAll(List<Solution> solutions);

    void deleteAll();
}
