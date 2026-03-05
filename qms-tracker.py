#!/usr/bin/env python3
"""
TPAAS QMS Implementation Tracker
Track ISO 9001:2015 certification readiness
"""

import sqlite3
from datetime import datetime
from pathlib import Path

DB_PATH = Path("/Users/g0atface/clawd/bots/tpaas/qms.db")

def init_db():
    """Initialize QMS tracking database"""
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(str(DB_PATH))
    c = conn.cursor()
    
    c.execute('''CREATE TABLE IF NOT EXISTS requirements
                 (id INTEGER PRIMARY KEY, iso_clause TEXT, area TEXT,
                  requirement TEXT, evidence_needed TEXT, status TEXT,
                  gap_score INTEGER, priority TEXT, owner TEXT)''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS nonconformities
                 (id INTEGER PRIMARY KEY, nc_number TEXT, date TEXT,
                  clause TEXT, description TEXT, root_cause TEXT,
                  corrective_action TEXT, status TEXT)''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS audits
                 (id INTEGER PRIMARY KEY, audit_type TEXT, date TEXT,
                  scope TEXT, findings TEXT, nc_count INTEGER, status TEXT)''')
    
    # Core requirements
    requirements = [
        ('5.1', 'Leadership', 'Quality Policy', 'Signed policy doc', 'pending', 20, 'high', 'MD'),
        ('5.2', 'Leadership', 'Quality Objectives', 'Objectives doc + KPIs', 'pending', 20, 'high', 'MD'),
        ('5.3', 'Leadership', 'Roles Defined', 'Org chart + JDs', 'pending', 15, 'medium', 'MD'),
        ('6.1', 'Planning', 'Risks Identified', 'Risk Register', 'pending', 40, 'high', 'QM'),
        ('6.1', 'Planning', 'Actions Taken', 'Treatment plans', 'pending', 30, 'medium', 'QM'),
        ('7.1', 'Support', 'People Competent', 'Competence matrix', 'pending', 35, 'high', 'HR'),
        ('7.1', 'Support', 'Infrastructure', 'Asset register', 'pending', 10, 'low', 'Ops'),
        ('8.2', 'Operations', 'Requirements Review', '3 review records', 'pending', 10, 'high', 'BD'),
        ('8.4', 'Operations', 'External Control', '3 supplier assessments', 'pending', 20, 'high', 'Procurement'),
        ('8.5', 'Operations', 'Production Control', 'Process records', 'pending', 10, 'medium', 'Ops'),
        ('9.1', 'Performance', 'KPIs Tracked', 'KPI dashboard', 'pending', 5, 'high', 'QM'),
        ('9.2', 'Performance', 'Internal Audit', 'Audit report', 'pending', 5, 'high', 'Lead Auditor'),
        ('9.3', 'Performance', 'Management Review', 'Review minutes', 'pending', 5, 'high', 'MD'),
        ('10.1', 'Improvement', 'NC Handling', 'NC log + CAs', 'pending', 5, 'high', 'QM'),
        ('10.2', 'Improvement', 'Continual Improvement', 'Improvement records', 'pending', 10, 'medium', 'QM'),
    ]
    
    for r in requirements:
        c.execute('''INSERT OR IGNORE INTO requirements
                     (iso_clause, area, requirement, evidence_needed, status, gap_score, priority, owner)
                     VALUES (?, ?, ?, ?, ?, ?, ?, ?)''', r)
    
    conn.commit()
    conn.close()

def get_dashboard():
    conn = sqlite3.connect(str(DB_PATH))
    c = conn.cursor()
    c.execute('SELECT COUNT(*) FROM requirements')
    total = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM requirements WHERE status = 'complete'")
    complete = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM requirements WHERE priority = 'high' AND status = 'pending'")
    high_pending = c.fetchone()[0]
    readiness = (complete / total * 100) if total > 0 else 0
    conn.close()
    return {'total': total, 'complete': complete, 'high_pending': high_pending, 'readiness': readiness}

def get_gaps():
    conn = sqlite3.connect(str(DB_PATH))
    c = conn.cursor()
    c.execute('''SELECT iso_clause, area, requirement, status, gap_score, priority, owner
                  FROM requirements ORDER BY gap_score DESC''')
    rows = c.fetchall()
    conn.close()
    return rows

def update_status(req_id, status):
    conn = sqlite3.connect(str(DB_PATH))
    c = conn.cursor()
    c.execute('UPDATE requirements SET status = ? WHERE id = ?', (status, req_id))
    conn.commit()
    conn.close()

def report():
    d = get_dashboard()
    gaps = get_gaps()
    out = f"""
========================================
TPAAS QMS IMPLEMENTATION REPORT
{datetime.now().strftime('%B %d, %Y')}
========================================

CERTIFICATION READINESS
=======================
Overall: {d['readiness']:.1f}%
Complete: {d['complete']}/{d['total']}
High Priority Pending: {d['high_pending']}

HIGH PRIORITY GAPS
==================
"""
    for clause, area, req, status, gap, priority, owner in gaps:
        if priority == 'high' and status == 'pending':
            out += f"• {clause} {req} (Gap: {gap}%, Owner: {owner})\n"
    out += """
GAP ANALYSIS
===========
"""
    for clause, area, req, status, gap, priority, owner in gaps:
        icon = '✅' if status == 'complete' else '⚠️'
        out += f"{icon} {clause} {area}: {req} ({gap}%)\n"
    return out

if __name__ == "__main__":
    import sys
    init_db()
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        if cmd == 'dash':
            d = get_dashboard()
            print(f"Ready: {d['readiness']:.1f}% | Complete: {d['complete']}/{d['total']} | High Pending: {d['high_pending']}")
        elif cmd == 'gaps':
            for g in get_gaps():
                print(f"{g[0]} {g[1]}: {g[2]} ({g[4]}%)")
        elif cmd == 'report':
            print(report())
        elif cmd == 'update' and len(sys.argv) > 3:
            update_status(int(sys.argv[2]), sys.argv[3])
        else:
            print("Usage: qms-tracker.py [dash|gaps|report|update <id> <status>]")
    else:
        print(report())
