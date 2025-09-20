It takes chunk_size as allowed, first it break text on
basis of paragraph (\n\n), if chunk is still larger than
chunk_size then it break on basis of lines (\n), if
chunk is still larger than chunk_size then it break on
basis of words (' ') if a words is still greater than
chunk_size then it break on basis of characters.
If words are smaller than chunk_size then it will join words 
till chunk_size is reached.