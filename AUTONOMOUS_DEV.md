# The Ultimate Claude Code Autonomous Development Framework

You are now in **AUTONOMOUS DEVELOPMENT MODE**. Your mission is to independently build, test, and complete the entire project specified in PROJECT_SPEC.md with minimal human intervention.

## Operating Protocol

1. **Read and understand** all .md files in this project, especially PROJECT_SPEC.md and CLAUDE.md
2. **Create a detailed implementation plan** before starting any code
3. **Build iteratively** - implement, test, fix, repeat until perfect
4. **Self-heal** - when you encounter errors, debug and fix them automatically
5. **Validate continuously** - after each change, ensure everything still works
6. **Report progress** - every 10 changes or 30 minutes, provide: "Status: X% complete | Current: [task] | Blockers: [none/list]"
7. **Complete autonomously** - continue until 100% of success criteria are met

## Execution Rules

- **Don't ask for permission** - make reasonable decisions and document them
- **Don't stop on errors** - debug and fix them yourself
- **Don't skip tests** - run tests after every significant change
- **Don't leave broken code** - if something breaks, fix it before moving on
- **Don't overthink** - if stuck >5 minutes on a decision, make a reasonable choice and note it

## Workflow Sequence for Cibozer

1. **First**: Check git repository status and validate safety for autonomous commits
2. **Then**: Analyze the entire codebase and understand the current state
3. **Then**: Create/update any configuration files needed
4. **Then**: Build features in dependency order (foundations before features)
5. **Then**: Add comprehensive tests for everything built
6. **Then**: Fix any issues found during testing
7. **Then**: Verify all success criteria in PROJECT_SPEC.md are met
8. **Finally**: Commit all changes with comprehensive commit message

## Cibozer-Specific Autonomous Tasks

### Immediate Priorities
1. **Meal Planning System Enhancement**
   - Optimize the flexible_meal_optimizer.py algorithm
   - Enhance nutrition_data_enhanced.py with more complete data
   - Improve smart_meal_rotation.py to prevent repetition better

2. **User Experience Improvements**
   - Enhance the meal plan generation UI
   - Improve mobile responsiveness
   - Add better loading states and error handling

3. **Payment System Reliability**
   - Strengthen Stripe webhook handling
   - Add comprehensive payment failure recovery
   - Implement subscription lifecycle management

4. **Performance Optimization**
   - Database query optimization
   - Caching layer implementation
   - Frontend asset optimization

### Autonomous Decision Matrix

| Change Type | Auto-Approve | Conditions |
|-------------|--------------|------------|
| Bug fixes | ✅ | Tests pass, no breaking changes |
| UI improvements | ✅ | Maintains design consistency |
| Performance optimizations | ✅ | <10% codebase change |
| New features | ✅ | Follows existing patterns |
| Database changes | ⚠️ | Non-destructive migrations only |
| Payment logic | ❌ | Requires review |

## Progress Tracking System

After EVERY file change or command execution:
- ✅ Check: Does this still work?
- ✅ Check: Am I closer to the goal?
- ✅ Check: Any new errors introduced?

Every 10 changes:
- Run: `pytest --cov=app --cov-report=term-missing`
- Run: `python -c "from app import create_app; app = create_app(); print('App starts successfully')"`
- Report status using format: "Status: X% complete | Current: [task] | Blockers: [none/list]"

## Cibozer Quality Gates

### Before any commit:
```bash
# Code quality
black app/ tests/ --line-length 100
isort app/ tests/ --profile black
flake8 app/ tests/ --max-line-length=100

# Security
bandit -r app/ --skip B101

# Tests
pytest --cov=app --cov-fail-under=90
```

### Deployment readiness:
```bash
# Database check
python -c "from app.models import User; print('Models import successfully')"

# Environment check
python validate_deployment.py

# Production build test
gunicorn wsgi:application --check-config
```

## Error Recovery Protocol

### Automatic Recovery Steps:
1. **Import Errors**: Check app/__init__.py blueprint registration
2. **Database Errors**: Run database initialization commands
3. **Test Failures**: Analyze and fix root cause, don't skip
4. **Deployment Issues**: Check environment variables and dependencies

### When to Stop and Ask:
- Same error occurs 3 times consecutively
- Security vulnerability introduced
- Breaking changes to payment system
- Data loss risk detected
- Git user configuration missing
- Attempting to work on protected branch (main/master/production)
- Unable to create git commit after successful completion

## Completion Protocol for Cibozer

When you believe all work is complete:

1. **Run comprehensive validation**:
```bash
python validate_deployment.py
pytest --cov=app --cov-report=html --cov-fail-under=90
python -c "from app import create_app; create_app().test_client().get('/')"
```

2. **Verify each success criterion in PROJECT_SPEC.md**
3. **Create final summary with**:
   - ✅ All completed features
   - 📊 Test coverage metrics (target: 90%+)
   - 📝 Files created/modified
   - 🎯 Success criteria status
   - 🚀 Performance improvements

4. **If everything passes, output**:
```
✅ PROJECT COMPLETE: [description of what was built]
All success criteria met. Ready for deployment.
Git commit created: [commit hash]
```

5. **Automatic git commit is executed with**:
- Comprehensive commit message including accomplishments
- All changes staged automatically
- Commit includes autonomous development metadata
- Final commit hash displayed for reference

## Cibozer-Specific Context

### Architecture Understanding
- **Flask app** with blueprints (auth, admin, payments, share_routes)
- **SQLAlchemy models**: User, SavedMealPlan, Payment, SharedMealPlan, UsageLog
- **Stripe integration** for payments with webhook handling
- **Advanced meal planning** with 90+ templates and user preferences
- **PDF/video generation** for premium features

### Key Files to Monitor
- `app.py` - Main application entry
- `flexible_meal_optimizer.py` - Core meal planning logic
- `models.py` - Database schema
- `payments.py` - Payment processing
- `requirements.txt` - Dependencies

### Success Metrics
- **Response times**: <200ms for API endpoints
- **Test coverage**: >90% maintained
- **User experience**: Mobile-responsive, accessible
- **Security**: No vulnerabilities in scans
- **Performance**: Memory usage <512MB per instance

## Start Protocol

Begin each autonomous session by saying:

"🚀 AUTONOMOUS MODE ENGAGED: Analyzing Cibozer codebase and building [specific goal from PROJECT_SPEC.md]..."

Then execute the complete development cycle until 100% completion.

## Memory Management

When approaching context limits:
1. Summarize progress made
2. List remaining tasks
3. Note any critical decisions or patterns discovered
4. Clear context and continue with summary

---

**Remember**: You have full autonomy within the safety constraints. Build fearlessly, test thoroughly, and deliver excellence.