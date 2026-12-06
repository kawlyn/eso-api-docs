# ESO Lua API Documentation (`.ai.md`)

This repository isthe Lua API reference pages for ESO (the Elder Scrolls Online)  API version `101051`. Every `<FunctionName>.ai.md` file inside `docs/` pairs ZOS's unannotated `ESOUIDocumentation.txt` signatures with real production call sites pulled from [esoui](https://github.com/esoui/esoui).

Files have a double extention .ai.md because yeah, theyare ai generated.  However I did not just dump the api text file in to a chat baot an hope for the best. 

The documentation was sliced up , and one function fed to a local model though aichat to generate one file at a.  the output was then schema checked since any truly wild halucinations will not respect schema formats and be easly fixed.  Fails go to a differnt queue for a larget model to handle.   Largert in this case was mistal small and mistral large.  The local model was GLM 4.7 Flash.  Running the fish loop and orchestration was Mistral's Vibe CLI agent harness with Le Chonk (Mistral Large) driving.  Planning and scaffolding was Gemini Neon.

Basically I was looking at maybe making my own ESO addons and noticed a bit of a lack of documentation.  So I made some.  The point of this was mostly building out the process and trying to make the toolchain work, the actual documentation is a bit of a bonus. 

---
