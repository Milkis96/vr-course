# vr-course 작업 계획 (Claude 작업 메모)

요청: "유니티6.3버전으로 진행해 20주차까지 다 만들어봐" (2026-12-30). 13~14주차는 Unity 쪽만(FBX 가져오기·소품 교체·2차 평가). Blender 조작 페이지는 만들지 않음.

## 작업 방식
- 원본: /mnt/project-files/vr-course/src/*.html (조각) → `python3 build.py` → 루트 *.html
- 저장소 클론: /home/claude/vr-course (github Milkis96/vr-course, main). 빌드 결과·assets·src·build.py 복사 후 커밋·푸시.
- 커밋 author: Milkis96 <Milkis96@users.noreply.github.com>, 메시지 끝에 Co-Authored-By/Claude-Session 줄.
- Pages는 사용자가 Settings > Pages에서 켜야 함 (API 403).

## 페이지 틀 (1주차와 동일)
- 첫 줄 `<!--title:제목 · VR 훈련 시뮬레이터 개발자 과정-->`
- header(.crumb "M? 이름 · NN주차 · N일차", h1 + span.sub, p.lead) → .hero(.vs 두 칸) → nav.steps 8개 → section#s1~s8 (1 정의 .key, 2 왜 .cards, 3 쓰는 법 .way.main/pre.code.cs, 4 표, 5 직접 해 보기 .lab + JS, 6 문제 .q details, 7 이럴 땐 .err, 8 다음 .links a.lk) → .nextprev → footer → <!--post--><script>…</script><!--/post-->
- 과제 페이지: 무엇을 내요 / 요구사항 / 시작 코드 / 결과 확인기 / 스스로 점검 / 채점 기준 / (학습 일지 등)
- 해요체, 훈련 시뮬레이터 예시(설비·밸브·압력·점검), "게임" 단어 쓰지 않기. JS는 textContent, addEventListener.
- pre 안 < > & 는 &lt; &gt; &amp;. window.hlC(code,true)로 C# 색칠.
- Unity 6.3 LTS 기준. File > Build Profiles(구 Build Settings), Meta Quest 빌드 프로필(Unity 6.1+, OpenXR 자동 설치, Vulkan, API 29+, IL2CPP ARM64), Create > Scripting > MonoBehaviour Script, Hub 템플릿 Universal 3D. XRI 3.x (3.5 문서 기준, XR Interaction Simulator, Starter Assets, Near-Far Interactor, Locomotion Mediator).

## 주차별 페이지 목록
- W01 ✓ unity, script, variable, operator, if, task
- W02 loop, binary, memory, array, git, task
- W03 method, string, debugger, class, inherit, task
- W04 collection, enum-struct, exception, event, canvas, task
- W05 project (미니 프로젝트 + 1차 평가 안내)
- W06 gameobject, lifecycle, prefab, input, vr-taste, task
- W07 physics, spawn, coroutine, scene-audio, task
- W08 asset, layout, tmp, task
- W09 flow, ui-events, build, task
- W10 vector, dot-cross, space, quaternion, task
- W11 raycast, navmesh, so, event-arch, vr-run, task
- W12 animator, state, urp, particle, asset3d, task
- W14 import, eval
- W15 xr-basics, setup, origin-sim, build, task
- W16 input-actions, locomotion, turn-vignette, task
- W17 interactor, grab, socket, lever, task
- W18 world-ui, hands, fade-audio, task
- W19 field, design, comfort, usability, task
- W20 budget, profiler, quest-tools, batching, task
