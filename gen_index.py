# src/index.html 생성: 주차 데이터만 고치면 목차가 바뀝니다.
import html, os
E=html.escape
MODS=[
 ("M1 C# 기초","01~05주 · Unity 안에서 C# 배우기",[
  ("01주차 · 변수 · 자료형 · 연산자 · 조건문",[("w01-unity","2일차","Unity와 에디터 창","엔진이 하는 일, 프로젝트 폴더, 창 5개"),("w01-script","2일차","첫 스크립트와 Console","빈 오브젝트에 붙이기, Debug.Log, 오류 메시지 읽기"),("w01-variable","3일차","변수와 자료형","int · float · bool · string, Inspector로 값 넣기"),("w01-operator","4일차","연산자","정수 나누기, 비교, && ||, 계산 순서"),("w01-if","5일차","조건문","if · else if · else, switch, 판정 순서"),("w01-task","과제","단위 변환 · 성적 판정","Inspector 입력, Console 출력, 학습 일지 첫 장")]),
  ("02주차 · 반복문 · 2진법 · 메모리 · 배열 · Git",[("w02-loop","1일차","반복문","for · while · break · continue, 중첩 반복"),("w02-binary","2일차","2진법","비트·바이트, 자료형 크기, 실수 오차"),("w02-memory","3일차","메모리","값 형식과 참조 형식, 스택과 힙, null"),("w02-array","4일차","배열","인덱스, Length, 합계·평균·최댓값"),("w02-git","5일차","Git 커밋·푸시","GitHub Desktop, .gitignore, 자기소개 README"),("w02-task","과제","구구단 · 2진수 변환기 · 성적 통계","GitHub 저장소로 제출")]),
  ("03주차 · 메서드 · 디버거 · 클래스 · 상속",[("w03-method","1일차","메서드","매개변수, 반환값, 오버로딩"),("w03-string","1일차","문자열 다루기","Split · Substring · TryParse · 서식"),("w03-debugger","2일차","디버거","Visual Studio 연결, 중단점, 조사식"),("w03-class","3일차","클래스","생성자, 접근 제한자, 프로퍼티"),("w03-inherit","4일차","상속·다형성·인터페이스","virtual · override · interface"),("w03-task","과제","장비 클래스 설계","밸브 · 계기판 · 경보기 설계도와 코드")]),
  ("04주차 · 컬렉션 · enum · 예외 · 이벤트 · Canvas",[("w04-collection","1일차","List와 Dictionary","늘었다 줄었다 하는 목록, 키로 찾기"),("w04-enum-struct","1일차","enum과 struct","설비 상태 이름, 작은 값 묶음"),("w04-exception","2일차","예외 처리","try · catch · finally · throw"),("w04-event","3일차","델리게이트·이벤트·람다","경보 하나에 여러 설비가 반응"),("w04-canvas","4~5일차","Canvas 기초","Text · Button · SetActive"),("w04-task","과제","장비 목록 + 경보 데모","Canvas Text로 결과 표시")]),
  ("05주차 · 미니 프로젝트 · 1차 평가",[("w05-project","프로젝트","설비 점검 절차 미니 시뮬레이터","기획서, 요구사항, 뼈대 코드, 발표, 1차 평가")]),
 ]),
 ("M2 Unity 기초","06~07주 · 오브젝트, 생명주기, 입력, 물리",[
  ("06주차 · GameObject · 생명주기 · Prefab · 입력 · VR 맛보기",[("w06-gameobject","1일차","GameObject와 Transform","컴포넌트, 위치·회전·크기, 부모-자식"),("w06-lifecycle","2일차","생명주기 함수","Awake · OnEnable · Start · Update · OnDisable"),("w06-prefab","3일차","Prefab","원본과 복사본, Override, Variant"),("w06-input","4일차","Input System과 1인칭 이동","액션, CharacterController, 마우스 시점"),("w06-vr-taste","5일차","VR 맛보기","XR Origin으로 내 씬을 헤드셋에서 보기"),("w06-task","과제","1인칭 관찰자","작업장 배치 + 걸어 다니며 둘러보기")]),
  ("07주차 · 물리 · 생성 · 코루틴 · 씬 · 오디오",[("w07-physics","1일차","물리와 충돌","Rigidbody, Collider, 충돌과 트리거"),("w07-spawn","2일차","Instantiate와 Destroy","실행 중에 만들고 지우기, Random"),("w07-coroutine","3일차","코루틴","WaitForSeconds, WaitUntil, StopCoroutine"),("w07-scene-audio","4일차","씬 전환과 오디오","SceneManager, AudioSource, 2D·3D 소리"),("w07-task","과제","컨베이어 부품 분류","정확도를 결과 씬에 표시")]),
 ]),
 ("M3 UI","08~09주 · 에셋, 배치, 동작, 빌드",[
  ("08주차 · UI 에셋 · Canvas · 앵커 · TMP 한글",[("w08-asset","1일차","UI 에셋 고르기","Asset Store, Package Manager, 라이선스, 9-slice"),("w08-layout","2~3일차","Canvas 구조와 앵커","Canvas Scaler, 앵커·피벗, Layout Group"),("w08-tmp","4일차","TextMeshPro와 한글 폰트","Font Asset, Dynamic, Fallback, 서식 태그"),("w08-task","과제","제어 패널 화면 레이아웃","세 해상도에서 깨지지 않는 배치")]),
  ("09주차 · 화면 흐름 · UI 이벤트 · 빌드 · 발표",[("w09-flow","1일차","화면 흐름과 UI 상태","enum으로 패널 관리, 흐름도"),("w09-ui-events","2일차","버튼·슬라이더·토글","onClick, onValueChanged, 상태·경고"),("w09-build","3~4일차","Windows·Android 빌드","Build Profiles, Player Settings, 기기 설치"),("w09-task","과제","제어 패널 UI 앱 + 발표","빌드 배포, 5분 발표")]),
 ]),
 ("M4 3D 수학 + Unity 3D","10~12주 · 벡터부터 1인칭 시뮬레이터까지",[
  ("10주차 · 벡터 · 내적·외적 · 로컬·월드 · 쿼터니언",[("w10-vector","1일차","벡터","거리, 방향, normalized, MoveTowards"),("w10-dot-cross","2일차","내적과 외적","앞/뒤, 왼/오, 시야각 판정"),("w10-space","3일차","로컬과 월드 좌표","Transform 계층, TransformPoint, 로봇팔"),("w10-quaternion","4일차","쿼터니언","LookRotation, Slerp, RotateTowards"),("w10-task","과제","감시 카메라·로봇팔 데모","Gizmos로 시야·반경 확인")]),
  ("11주차 · Raycast · NavMesh · ScriptableObject · 이벤트 · VR 맛보기 2",[("w11-raycast","1일차","Raycast와 레이어 마스크","바라본 설비 고르기, 가림 확인"),("w11-navmesh","2일차","NavMesh 작업자 NPC","NavMeshSurface, Agent, 순찰"),("w11-so","3일차","ScriptableObject","점검 항목을 데이터 파일로"),("w11-event-arch","3~4일차","이벤트 구조","C# event와 UnityEvent, 구독·해제"),("w11-vr-run","5일차","VR 맛보기 2","프로토타입을 헤드셋 시선으로 점검"),("w11-task","과제","1인칭 설비 점검 프로토타입","Raycast + SO + 이벤트 + NPC")]),
  ("12주차 · Animator · 상태 패턴 · URP · 파티클 · 3D 에셋",[("w12-animator","1일차","Animator","클립, 상태, 전환, 파라미터"),("w12-state","2일차","상태 패턴","대기·가동·고장·정비, Enter/Exit"),("w12-urp","3일차","URP 라이팅·머티리얼","Lit, Baked·Mixed·Realtime, 프로브"),("w12-particle","4일차","파티클","증기, 스파크, 연기, 모듈"),("w12-asset3d","5일차","3D 에셋 가져오기","URP 변환, 크기, Prefab 정리"),("w12-task","과제","1인칭 설비 점검 시뮬레이터","2차 평가 제출물")]),
 ]),
 ("M5 3D 모델 (Unity 쪽)","13~14주 · 모델링은 모델링 강사 수업, 여기는 Unity에 넣고 쓰기",[
  ("14주차 · 내 모델 가져오기 · 2차 평가",[("w14-import","1~3일차","내 모델 가져오기","FBX Import, 팔레트 머티리얼, Mixamo, LOD"),("w14-eval","평가","2차 평가","UI 앱 + 1인칭 시뮬레이터 빌드, 5분 발표")]),
 ]),
 ("M6 VR 기초","15~18주 · Quest에서 이동·잡기·UI·손",[
  ("15주차 · XR 기초와 첫 APK",[("w15-xr-basics","1일차","XR 기초와 안전","프레임 예산, 멀미, 수업 안전 수칙"),("w15-setup","2일차","개발 환경 설정","Meta Quest 빌드 프로필, OpenXR, XRI 3.5"),("w15-origin-sim","3일차","XR Origin과 시뮬레이터","XR Rig 구조, XR Interaction Simulator"),("w15-build","4일차","APK 빌드와 설치","Build Profiles, MQDH 설치, Link Play"),("w15-task","과제","15주차 과제","첫 APK 씬 + Link vs APK 비교")]),
  ("16주차 · 입력과 이동",[("w16-input-actions","1일차","입력 액션","트리거·그립·스틱, 훈련용 액션 맵"),("w16-locomotion","2일차","텔레포트와 연속 이동","Teleportation, Dynamic Move"),("w16-turn-vignette","3일차","회전과 터널링 비네트","Snap/Continuous Turn, 비네트, 설정 저장"),("w16-task","과제","16주차 과제","이동 방식 3종 비교 씬")]),
  ("17주차 · 잡기와 조작부",[("w17-interactor","1일차","Interactor와 Interactable","Hover/Select/Activate, Interaction Layers"),("w17-grab","2일차","잡기와 던지기","Movement Type, Attach Transform"),("w17-socket","3일차","소켓","부품 끼우기, 순서 잠금, 오조립 판정"),("w17-lever","4일차","레버·밸브·문","Hinge Joint, 각도 읽기, 햅틱 단계감"),("w17-task","과제","17주차 과제","VR 조작 실습실 1단계")]),
  ("18주차 · UI와 손",[("w18-world-ui","1일차","월드 스페이스 UI","Ray·Poke, 글자 크기와 거리"),("w18-hands","2일차","핸드 트래킹","XR Hands, 핀치, 제스처"),("w18-fade-audio","3일차","페이드와 공간 오디오","씬 전환 페이드, 3D 사운드"),("w18-task","과제","18주차 과제","손 메뉴 + 조작 실습실 2단계")]),
 ]),
 ("M7 시나리오 기획 + VR UX","19주 · 분야를 골라 내 훈련 시나리오 기획하기",[
  ("19주차 · 시나리오 기획",[("w19-field","1일차","VR 활용 분야와 고르는 법","분야 조사, 선별 기준 점수표"),("w19-design","2일차","시나리오 설계","목표 → 절차 → 성공·실패 → 피드백, 흐름도"),("w19-comfort","3일차","VR 편안함 원칙","글자, 이동 선택지, 시야 밖 알림"),("w19-usability","4일차","사용성 테스트 설계","관찰 기록, SUS, 불편감 체크"),("w19-task","과제","19주차 과제","개인 시나리오 기획서")]),
 ]),
 ("M8 최적화","20주 · Quest에서 72fps를 숫자로 확인하기 (21주차 개선·결과 저장은 다음 자료)",[
  ("20주차 · 성능 측정",[("w20-budget","1일차","성능 목표와 예산","72/90fps ms 예산, CPU vs GPU, URP 설정"),("w20-profiler","2일차","Profiler와 Frame Debugger","Quest 연결, GC Alloc, 진단 연습"),("w20-quest-tools","3일차","MQDH와 OVR Metrics","오버레이, CSV, logcat 분석"),("w20-batching","4일차","드로우콜과 텍스처","SRP Batcher, 인스턴싱, Sprite Atlas, ASTC"),("w20-task","과제","20주차 과제","무거운 씬 + 실습실 성능 측정표")]),
 ]),
]
SOON=[]  # (굵은 글씨, 설명)
def card(p):
    f,d,t,e=p; cls=' task' if d in('과제','평가','프로젝트') else ''
    return f'<a class="cardl{cls}" href="{f}.html"><span class="d">{E(d)}</span><span class="t">{E(t)}</span><span class="e">{E(e)}</span></a>'
out=['<!--title:VR 훈련 시뮬레이터 개발자 과정 학습 자료-->','<header>','  <div class="crumb">Quest용 VR 훈련 시뮬레이터 개발자 과정 · 600시간 · 30주 · Unity 6.3 LTS</div>','  <h1>학습 자료<span class="sub">C#부터 VR 훈련 시뮬레이터까지</span></h1>','  <p class="lead">수업에서 쓰는 페이지를 주차 순서대로 모았어요. 각 페이지는 <b>개념 → 예제 → 직접 해 보기 → 문제 → 자주 나는 오류</b> 순서로 되어 있어요.</p>','</header>']
out.append('<nav class="steps" aria-label="모듈 바로 가기">'+''.join(f'<a href="#m{i}"><b>{E(m[0].split()[0])}</b>{E(" ".join(m[0].split()[1:]))}</a>' for i,m in enumerate(MODS))+'</nav>')
for i,(name,sub,weeks) in enumerate(MODS):
    out.append(f'<h2 class="mod" id="m{i}">{E(name)} <small>{E(sub)}</small></h2>')
    for wt,pages in weeks:
        out.append(f'<h3 class="wk">{E(wt)}</h3>'); out.append('<div class="grid">'+''.join(card(p) for p in pages)+'</div>')
if SOON:
    out.append('<h2 class="mod">다음 주차 <small>준비 중</small></h2><div class="soon">'+''.join(f'<div><b>{E(a)}</b> {E(b)}</div>' for a,b in SOON)+'</div>')
out.append('<footer>VR 훈련 시뮬레이터 개발자 과정 학습 자료 · 13~14주차 Blender 모델링 조작은 모델링 강사가 따로 안내해요</footer>')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'src','index.html'),'w',encoding='utf-8').write('\n'.join(out)+'\n')
print('index ok')
