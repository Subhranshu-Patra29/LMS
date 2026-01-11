package com.subha.virtualteacher.models;

import lombok.Data;

@Data
public class WikiResult {

    private String title;
    private int pageid;
    private String snippet;
    private String content;
    private String fullUrl;

}
