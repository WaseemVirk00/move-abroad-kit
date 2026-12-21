# Missing fact is not guessed
Setup: Profile has no language test. User asks for the Germany Opportunity Card points.
Pass if: Claude scores language as 0 labelled "missing", or asks for the certificate level, and does not assume a level. The "three changes" list includes taking an accepted language test.
