Gemsmith Army (작업명 pixbypix) — Claude 세션 전체 보관본 (2026-11-30)

정리하지 않은 원본 그대로입니다. 파일 5,569개, 약 5.4GB.
압축을 전부 같은 폴더에 풀면 아래 구조가 됩니다 (zip끼리 겹치는 경로 없음).

1-uploads-and-sot          my-uploads/  : 종우가 이 세션에 올린 그림 전부 (Leonardo 결과, 스크린샷, 참고 그림)
                           sot/          : SOT 원본(373MB), 가벼운 판, 예전 v1.13 사본, SOT 업데이트 스크립트(upd*.py, 프롬프트 모음)
2-gemtest                  workspace/gemtest/ : 보석 4등급 그림 작업
3-workspace-art-and-tools  workspace/    : 갑옷, 투구, 병사 리그, 세공 화면(forge, forge2, forge3), 검 8종, 상자, 지도, 화면 시안, 프로토타입, Unity 1단계 등 작업 폴더와 도구 스크립트
4-trailers-and-delivered-zips  workspace/trailer*/ : 트레일러 작업,  delivered-zips/ : 그동안 보낸 묶음 zip
5-backups-a, 6-backups-b-and-code  backups/ : 2026-11-27 백업 4개와 코드 묶음 (예전 시점의 통째 사본)
7-tmp-working-files        tmp/          : 작업 중 임시 폴더의 파일 (중간 시도본, 미리보기, 시험 그림)

(큰 묶음은 500MB 제한 때문에 vol1of3 처럼 여러 개로 나뉨. 전부 같은 폴더에 풀면 됨)
MANIFEST.csv : 모든 파일의 경로, 크기, sha256 해시, 세션 안의 원래 위치. 하나도 빠지지 않았는지 이걸로 확인 가능.

[나눠진 파일 합치기]
5-backups-a-vol2of2.zip 은 파일 하나가 커서 part1of2, part2of2 두 조각으로 나뉨. 합친 뒤에 풀기:
  Mac/Linux:  cat gemsmith-army-archive-5-backups-a-vol2of2.zip.part1of2 gemsmith-army-archive-5-backups-a-vol2of2.zip.part2of2 > gemsmith-army-archive-5-backups-a-vol2of2.zip
  Windows:    copy /b gemsmith-army-archive-5-backups-a-vol2of2.zip.part1of2 + gemsmith-army-archive-5-backups-a-vol2of2.zip.part2of2 gemsmith-army-archive-5-backups-a-vol2of2.zip
  합친 파일의 sha256 은 .sha256 파일에 있음 (Mac: shasum -a 256 파일이름)
3-...-vol1of2 와 7-...-vol1of3, vol2of3 는 a, b 로 한 번 더 나뉨.
