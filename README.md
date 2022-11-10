This program requires that you have installed ImageMagick
https://imagemagick.org/script/download.php
On Mac, if you have homebrew, you can do `brew install imagemagick`

To run, put the full paths of the collections into a csv file. do not include headers. See example.csv in this repository for what the csv should look like.

Then call the program in your terminal like so `python3 [path_to_program] [path_to_csv]` For example, on my computer, the commanad might look like `python3 /Users/lpenland/projects/tiffs_to_pdfs/tiffs_to_pdf.py /Users/lpenland/projects/tiffs_to_pdfs/example.csv`

It will give you progress updates in your terminal, and when it is finished running it will generate a report with a list of the pdfs that it created.