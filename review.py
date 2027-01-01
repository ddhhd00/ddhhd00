"""분기별 보안 점검 예제. 가상 데이터만 사용하며 외부 시스템에 연결하지 않습니다.
실행 방법: python3 review.py
"""
import sqlite3


def compare(previous, current):
    """동일 자산에서 동일 항목이 반복될 때만 잔존으로 분류한다."""
    before, after = set(previous), set(current)
    return {
        "신규": sorted(after - before),
        "잔존": sorted(before & after),
        # 점검 범위 변경이나 누락도 가능하므로 조치 완료로 단정하지 않는다.
        "재확인": sorted(before - after),
    }


def review_access(db, as_of):
    """종료일 당일까지 유효한 권한을 가정한다. 승인 이력이 없으면 확인 대상으로 둔다."""
    return db.execute("""
        SELECT DISTINCT g.account, g.service, g.role
        FROM grants AS g
        WHERE NOT EXISTS (
            SELECT 1 FROM approvals AS a
            WHERE a.account = g.account AND a.service = g.service
              AND a.role = g.role AND date(?) BETWEEN date(a.start) AND date(a.end)
        )
        ORDER BY g.account, g.service, g.role
    """, (as_of,)).fetchall()


def demo():
    previous = [('A', 'DEMO-01'), ('B', 'DEMO-02')]
    current = [('A', 'DEMO-01'), ('C', 'DEMO-02'), ('C', 'DEMO-02')]
    changes = compare(previous, current)
    assert changes == {'신규': [('C', 'DEMO-02')], '잔존': [('A', 'DEMO-01')],
                       '재확인': [('B', 'DEMO-02')]}
    print(changes)

    db = sqlite3.connect(':memory:')
    db.executescript("""
        CREATE TABLE grants(account TEXT, service TEXT, role TEXT);
        CREATE TABLE approvals(account TEXT, service TEXT, role TEXT, start TEXT, end TEXT);
        INSERT INTO grants VALUES ('U1','LMS','read'), ('U2','LMS','edit'),
                                  ('U3','LMS','read'), ('U1','LMS','edit');
        INSERT INTO approvals VALUES
            ('U1','LMS','read','2026-01-01','2026-03-31'),
            ('U2','LMS','edit','2026-01-01','2026-03-30'),
            ('U3','LMS','read','2026-04-01','2026-06-30');
    """)
    pending = review_access(db, '2026-03-31')
    db.close()
    assert pending == [('U1','LMS','edit'), ('U2','LMS','edit'), ('U3','LMS','read')]
    print('승인 내역 확인 필요', pending)


if __name__ == '__main__':
    demo()
