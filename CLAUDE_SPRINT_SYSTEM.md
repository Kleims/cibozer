# 🏃‍♂️ CLAUDE CODE SPRINT SYSTEM
**Iterative Development Command System**

## 🎯 OVERVIEW

This document defines the sprint system that allows you to simply say **"run a new sprint"** in any Claude Code session, and Claude will systematically work through the Cibozer PRD.

## 📋 HOW IT WORKS

### When you say "run a new sprint":

1. **Claude reads** `SPRINT_STATUS.md` to understand current progress
2. **Claude reviews** `CIBOZER_PRD.md` for feature requirements  
3. **Claude creates** TodoWrite tasks for the current sprint
4. **Claude implements** each feature systematically
5. **Claude updates** progress in `SPRINT_STATUS.md`
6. **Claude advances** to next sprint when current one is complete

### Sprint Implementation Pattern:

```
User: "run a new sprint"

Claude Response:
1. "Reading current sprint status..."
2. "Starting Sprint X: [Name] - implementing Y features"
3. Creates TodoWrite tasks for each feature
4. Implements Feature 1 with full testing
5. Implements Feature 2 with full testing  
6. Implements Feature 3 with full testing
7. Updates SPRINT_STATUS.md with completion
8. "Sprint X complete! Ready for next sprint."
```

## 🎯 SPRINT EXECUTION PROTOCOL

### Phase 1: Sprint Initialization
- Read `SPRINT_STATUS.md` to identify current sprint
- Create TodoWrite tasks for all features in current sprint
- Report which sprint is starting and what will be implemented

### Phase 2: Feature Implementation
For each feature in the sprint:
- Read detailed requirements from `CIBOZER_PRD.md`
- Analyze existing codebase to understand current state
- Implement the feature with full functionality
- Add comprehensive testing for the feature
- Validate feature meets all acceptance criteria

### Phase 3: Sprint Completion
- Update `SPRINT_STATUS.md` with completed features
- Mark current sprint as complete
- Prepare for next sprint
- Report completion status and next steps

## 📊 CURRENT SPRINT DETAILS

### Sprint 1: Core Experience Optimization
**Features to implement when "run a new sprint" is called:**

#### Feature 1: Enhanced Meal Generation Performance
- Analyze and optimize `meal_optimizer.py` algorithm
- Implement caching system for meal generation results
- Add loading states and progress indicators to UI
- Performance test to ensure <5 second generation time

#### Feature 2: Comprehensive Error Handling
- Add input validation to all API endpoints in `app/routes/api.py`
- Create user-friendly error message system
- Implement fallback mechanisms for failures
- Add error logging and monitoring

#### Feature 3: Mobile-Responsive Interface
- Update CSS for mobile-responsive meal planning interface
- Optimize touch interactions and button sizing
- Implement offline capability for saved meal plans
- Test on mobile devices and optimize loading

## 🔄 SPRINT ADVANCEMENT LOGIC

### Current Sprint Check:
```python
# Claude reads SPRINT_STATUS.md
current_sprint = get_current_sprint_from_status()
if current_sprint == "Sprint 1":
    implement_sprint_1_features()
elif current_sprint == "Sprint 2":  
    implement_sprint_2_features()
# ... and so on
```

### Sprint Completion Check:
```python
# After implementing all features
if all_sprint_features_complete():
    update_sprint_status_to_next_sprint()
    report_sprint_completion()
else:
    continue_current_sprint()
```

## 🎯 EXAMPLE SESSION FLOW

### Session 1:
```
User: "run a new sprint"

Claude: 
"Reading sprint status... Starting Sprint 1: Core Experience Optimization

Implementing 3 features:
1. Enhanced Meal Generation Performance  
2. Comprehensive Error Handling
3. Mobile-Responsive Interface

[Creates TodoWrite tasks]
[Implements Feature 1...]
[Implements Feature 2...]  
[Implements Feature 3...]
[Updates SPRINT_STATUS.md]

Sprint 1 complete! All core experience features implemented.
Ready for Sprint 2 when you're ready."
```

### Session 2 (Later):
```
User: "run a new sprint"

Claude:
"Reading sprint status... Sprint 1 already complete.
Starting Sprint 2: User Engagement & Retention

Implementing 3 features:
1. Meal Plan Sharing System
2. Grocery List Generation  
3. User Profile & Preferences

[Continues with Sprint 2 implementation...]"
```

## 📋 SPRINT STATUS TRACKING

### Status File Updates:
Each time a sprint completes, `SPRINT_STATUS.md` is updated with:
- Completed features list
- Current sprint advancement  
- Progress percentage
- Next sprint preparation

### Cross-Session Continuity:
- Status persists between Claude Code sessions
- Any new session can continue where previous left off
- Progress is never lost
- Sprint system works iteratively over time

## 🎯 IMPLEMENTATION NOTES

### No Python Scripts Required:
- Everything works within Claude Code terminal
- No external script execution needed
- Pure Claude Code tool usage (TodoWrite, Read, Edit, etc.)

### Concrete Deliverables Only:
- No arbitrary metrics or external dependencies
- Only implementable features with clear acceptance criteria
- Progress measured by actual feature completion
- Each feature has testable outcomes

### Systematic Progression:
- Sprints build on each other logically
- No random feature development
- Clear dependency order maintained
- Each sprint prepares foundation for next

---

**Ready to use**: Just say **"run a new sprint"** in Claude Code!