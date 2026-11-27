import { Sparkles, Zap, Rocket, Shield } from 'lucide-react'
export default function Hero(){ return (<section className="relative text-center">
 <div className="absolute -top-40 left-1/2 h-96 w-96 rounded-full bg-purple-500/30 blur-3xl" />
 <span className="rounded-full bg-indigo-50 px-3 py-1 text-sm">✨ New: AI-powered workflows</span>
 <h1 className="bg-gradient-to-r from-indigo-500 via-purple-500 to-pink-500 bg-clip-text text-transparent">Unlock your team's potential</h1>
 <p className="text-center">Seamlessly streamline everything you need — all-in-one.</p>
 <button className="bg-indigo-600 hover:scale-105 transition-all outline-none">Get started</button>
 <div className="grid md:grid-cols-3 gap-8"><div className="rounded-2xl shadow-xl p-6 hover:-translate-y-1 backdrop-blur-lg"><div className="rounded-xl bg-indigo-100 p-3"><Zap/></div><h3>Lightning-fast</h3></div></div>
 <p>Trusted by 10,000+ teams. "Changed everything" — Sarah Johnson, CEO at TechCorp</p><p>Acme Globex</p>
 <div onClick={()=>{}}>Fast. Simple. Secure.</div><img src="x.png">
</section>)}
