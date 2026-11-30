import {Activity, ArrowDownRight, ArrowRight, BarChart3, Database, Network, Radio, ShieldCheck} from 'lucide-react';

export function Mark(){
  return <svg viewBox="0 0 32 32" width="29" height="29" fill="none" aria-hidden="true"><path d="M16 2.75 27.5 7v9.2c0 5.5-4.9 10-11.5 13-6.6-3-11.5-7.5-11.5-13V7L16 2.75Z" stroke="currentColor" strokeWidth="1.55"/><path d="M7.5 16h4.3l2.1-4.2 3.1 8.2 2.3-4h5.3" stroke="currentColor" strokeWidth="1.55" strokeLinecap="round" strokeLinejoin="round"/></svg>;
}

const workflows=[
  {title:'Investigate network flows', description:'Search saved traffic by IP address, port, protocol or dataset label.', href:'#/flows', icon:Network},
  {title:'Evaluate detection models', description:'Compare grouped validation and held-out results without mixing the two.', href:'#/models', icon:BarChart3},
  {title:'Trace the evidence', description:'Review dataset provenance and the scope behind each benchmark.', href:'#/datasets', icon:Database},
];

export function Landing({summary,loading,error}:{summary:{valid_flows?:number; feature_windows?:number; candidates?:number}|null;loading:boolean;error:string}){
  const format=(n?:number)=>n==null?'—':n.toLocaleString('en-US');
  return <>
    <section className="landing-hero" aria-labelledby="landing-heading">
      <div className="landing-frame hero-layout">
        <div className="hero-copy">
          <h1 id="landing-heading">See beyond the traffic.<br/><span>Detect the threat.</span></h1>
          <p>Investigate historical network traffic, explore the evidence behind attack labels, and see how machine learning models perform on held-out data.</p>
          <div className="hero-actions"><a className="primary-action" href="#/overview">Open dashboard <ArrowRight size={17}/></a><a className="secondary-action" href="#/flows">Explore threat analysis <ArrowDownRight size={16}/></a></div>
          <div className="hero-note"><ShieldCheck size={15}/> Read-only research lab <span aria-hidden="true">/</span> No live monitoring</div>
        </div>
        <aside className="hero-preview" aria-label="Saved benchmark preview">
          <div className="preview-header"><Activity size={17}/><strong>Benchmark snapshot</strong><span className={`status-dot ${error?'amber':loading?'neutral':'green'}`} aria-hidden="true"/></div>
          <dl>{[[format(summary?.valid_flows),'Validated flows'],[format(summary?.feature_windows),'Feature windows'],[format(summary?.candidates),'Model candidates']].map(([value,label])=><div key={label}><dt>{label}</dt><dd>{value}</dd></div>)}</dl>
          <div className="preview-footer" role="status">{loading?'Checking saved evidence…':error?'Benchmark unavailable':<><Radio size={13}/> Saved historical evidence</>}</div>
        </aside>
      </div>
    </section>
    <div className="landing-frame landing-workflows">
      <h2>Explore the workspace</h2>
      <div className="workflow-grid">{workflows.map(({title,description,href,icon:Icon})=><a href={href} key={href}><Icon size={21}/><div><strong>{title}</strong><p>{description}</p></div><ArrowRight size={16}/></a>)}</div>
    </div>
    <footer className="landing-frame landing-footer"><span>Cyber Threat Detection Lab</span><a href="#/health">System health <ArrowRight size={14}/></a></footer>
  </>;
}
