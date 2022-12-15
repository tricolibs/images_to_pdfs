This program requires that you have GhostScript on your computer. You may already have GhostScript. To check on Mac, simply type `gs -h` in your terminal. On Windows try `GSWIN64 -h` If GhostScript is installed, you will see help information. If it is not installed, you will see an error. Follow the instructions here to install: https://www.ghostscript.com/releases/gsdnld.html, or if you have a Mac and Homebrew, you can do `brew install ghostscript`

You will also need two python modules: 

1. img2pdf https://github.com/myollie/img2pdf 
2. ghostscript https://pypi.org/project/ghostscript/ 

You should be able to do this using `pip install img2pdf` and `pip install ghostscript` 

To run, put the full paths of the collections into a csv file. Do not include headers. See example.csv in this repository for what the csv should look like.

This program can now be run on either tiff or jpg file formats. You need pass a parameter in the command line that tells the program which format to look for. 

You can call the program in your terminal like so `python3 [path_to_program] [path_to_csv] tiff` for tiffs, or in the case of jpgs, you can do `python3 [path_to_program] [path_to_csv] jpg`. For example, on my computer, the command might look like `python3 /Users/lpenland/projects/images_to_pdfs/images_to_pdf.py /Users/lpenland/projects/images_to_pdfs/example.csv tiff` (If you only have one version of Python on your computer, you can leave off the version number, in my case "3", after "python").

It will give you progress updates in your terminal, and when it is finished running it will generate a report with a list of the pdfs that it created. It may take a long time for folders that contain a lot of images, and if the folder is too large, it may skip it. 

This program works by looking in a directory from the csv that you give it, finding images, adding those images to a multi-page pdf, compressing the pdf, and saving the pdf in the directory. The program is capable of finding nested directories and doing the same steps outlined above. 